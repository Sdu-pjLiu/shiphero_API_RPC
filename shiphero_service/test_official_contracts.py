"""用 2026-12-15 审计时读取的官方定义验证类型，防止查询和 RPC 同时写错而内部检查仍通过。"""
import ast
import json
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile
from pathlib import Path
from unittest import TestCase

from google.protobuf.json_format import ParseDict
from graphql import FragmentDefinitionNode, FragmentSpreadNode, InlineFragmentNode, OperationDefinitionNode, parse, print_ast
from graphql.language import VariableNode
from graphql.type import GraphQLBoolean, GraphQLFloat, GraphQLID, GraphQLInt, GraphQLString
from rest_framework import serializers

from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.services import service_shiphero as service
from shiphero_service.serializers.mutation_input import MutationInput, request_values

ROOT = Path(__file__).resolve().parents[1]


def named_type(value):
    return value.replace("[", "").replace("]", "").replace("!", "")


class OfficialContractTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.snapshot = json.loads((ROOT / "docs/audit/schema_contract_20261215.json").read_text("utf-8"))
        cls.definitions = cls.snapshot["definitions"]
        cls.methods = {
            (("query_node" if m.name == "GetNode" else "mutation_node")
             if m.output_type.fields_by_name["data"].message_type.fields[0].name == "node"
             else m.output_type.fields_by_name["data"].message_type.fields[0].name): m
            for m in pb.DESCRIPTOR.services_by_name["ShipHeroRpcController"].methods
        }

    def test_snapshot_covers_green_excel_rows_in_order(self):
        """新增或调整绿色行后，不能沿用漏掉新接口的旧核对快照。"""
        ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        with ZipFile(ROOT / "docs/ShipHero_API.xlsx") as archive:
            styles = ET.fromstring(archive.read("xl/styles.xml"))
            fills = list(styles.find("s:fills", ns))
            green = {
                str(index)
                for index, style in enumerate(styles.find("s:cellXfs", ns))
                if "92D050" in ET.tostring(fills[int(style.get("fillId", "0"))], encoding="unicode")
            }
            strings = []
            if "xl/sharedStrings.xml" in archive.namelist():
                strings = ["".join(item.itertext()) for item in ET.fromstring(archive.read("xl/sharedStrings.xml"))]
            rows = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
            actual = []
            for row in rows.findall(".//s:sheetData/s:row", ns):
                for cell in row:
                    if cell.get("r") != "C" + row.get("r") or cell.get("s") not in green:
                        continue
                    value = cell.find("s:v", ns)
                    value = value.text if value is not None else "".join(cell.find("s:is", ns).itertext())
                    actual.append((int(row.get("r")), strings[int(value)] if cell.get("t") == "s" else value))
        self.assertEqual(actual, [(item["row"], item["name"]) for item in self.snapshot["operations"]])
        self.assertEqual({item.get("document", item["name"]) for item in self.snapshot["operations"]}, set(self.methods))

    def scalar_type(self, schema_type, field, path):
        if schema_type in ("GenericScalar", "JSONObjectScalar", "JSONString"):
            self.assertIsNotNone(field.message_type, path)
            self.assertEqual(field.message_type.full_name, "google.protobuf.Value", path)
        else:
            # ID、日期、精确十进制以及枚举使用字符串；BigInt 保留 int64。
            expected = {"Int": 5, "BigInt": 3, "Boolean": 8, "Float": 1}.get(schema_type, 9)
            self.assertEqual(field.type, expected, f"{path}: {schema_type}")

    def check_output(self, selection, message, schema_type, fragments, path):
        definition = self.definitions[schema_type]
        fields = {f["name"]: f for f in definition.get("fields", [])}
        for item in selection.selections:
            if isinstance(item, InlineFragmentNode):
                branch = item.type_condition.name.value
                self.assertIn(branch, definition.get("types", []), path)
                self.check_output(item.selection_set, message, branch, fragments, path)
                continue
            if isinstance(item, FragmentSpreadNode):
                fragment = fragments[item.name.value]
                self.assertEqual(fragment.type_condition.name.value, schema_type, path)
                self.check_output(fragment.selection_set, message, fragment.type_condition.name.value, fragments, path)
                continue
            key = item.name.value
            current = f"{path}.{key}"
            if key == "__typename":
                self.assertEqual(message.fields_by_name[(item.alias or item.name).value].type, 9, current)
                continue
            self.assertIn(key, fields, current)
            spec = fields[key]
            self.check_arguments(item, spec.get("args", []), current)
            field = message.fields_by_name[(item.alias or item.name).value]
            self.assertEqual(field.is_repeated, spec["type"].lstrip("!").startswith("["), current)
            if item.selection_set:
                self.check_output(item.selection_set, field.message_type, named_type(spec["type"]), fragments, current)
            else:
                self.scalar_type(named_type(spec["type"]), field, current)

    def check_arguments(self, field, definitions, path):
        """校验参数所在层级及类型，包括片段里的分页参数和写死的字面量。"""
        expected = {item["name"]: item for item in definitions}
        actual = {item.name.value: item.value for item in field.arguments or ()}
        self.assertFalse(set(actual) - set(expected), path)
        required = {key for key, spec in expected.items()
                    if spec["type"].endswith("!") and "default" not in spec}
        self.assertFalse(required - set(actual), path)
        scalars = {"Int": GraphQLInt, "Float": GraphQLFloat, "String": GraphQLString,
                   "Boolean": GraphQLBoolean, "ID": GraphQLID}
        for key, value in actual.items():
            kind = expected[key]["type"]
            if isinstance(value, VariableNode):
                self.assertIn(self.variable_types[value.name.value], (kind, kind + "!"), f"{path}({key})")
            elif named_type(kind) in scalars and not kind.startswith("["):
                # parse_literal 会拒绝 Int 接受字符串、Int 溢出、String 接受布尔等错误。
                scalars[named_type(kind)].parse_literal(value)

    def check_input(self, schema_type, message, serializer, path, seen):
        key = (schema_type, message.full_name)
        if key in seen:
            return
        seen.add(key)
        fields = {f["name"]: f for f in self.definitions[schema_type]["fields"]}
        self.assertEqual(set(fields), set(message.fields_by_name) - {"null_fields", "empty_lists"}, path)
        required = {f["name"] for f in fields.values() if f["type"].endswith("!")}
        # order_create 的操作说明额外要求至少一行商品，虽然输入类型的列表本身可空。
        documented = {"line_items"} if schema_type == "CreateOrderInput" else set()
        self.assertFalse(set(serializer.mandatory) - required - documented, path)
        for name, spec in fields.items():
            field = message.fields_by_name[name]
            current = f"{path}.{name}"
            self.assertEqual(field.is_repeated, spec["type"].startswith("["), current)
            declared = serializer.fields[name]
            if spec["type"].endswith("!") and "default" not in spec:
                self.assertTrue(declared.required or name in serializer.mandatory, current)
            if field.message_type and field.message_type.full_name != "google.protobuf.Value":
                nested = declared.child if isinstance(declared, serializers.ListSerializer) else declared
                self.check_input(named_type(spec["type"]), field.message_type, nested, current, seen)
            else:
                self.scalar_type(named_type(spec["type"]), field, current)
                enum = self.definitions.get(named_type(spec["type"]), {})
                if enum.get("kind") == "enum":
                    self.assertEqual(set(serializer.choices.get(name, ())), {v["name"] for v in enum["values"]}, current)

    @staticmethod
    def selection_tree(selection, fragments):
        result = {}
        for item in selection.selections:
            if isinstance(item, FragmentSpreadNode):
                result.update(OfficialContractTests.selection_tree(fragments[item.name.value].selection_set, fragments))
            elif isinstance(item, InlineFragmentNode):
                result.update(OfficialContractTests.selection_tree(item.selection_set, fragments))
            elif item.name.value != "__typename":
                result[item.name.value] = OfficialContractTests.selection_tree(item.selection_set, fragments) if item.selection_set else {}
        return result

    def includes_tree(self, expected, actual, path):
        for name, child in expected.items():
            self.assertIn(name, actual, f"{path}.{name}")
            self.includes_tree(child, actual[name], f"{path}.{name}")

    def test_green_apis_match_official_types_and_expanded_fields(self):
        """按 Excel 行顺序检查根参数、官方展开路径以及每个选中字段的类型和列表基数。"""
        for entry in self.snapshot["operations"]:
            name = entry["name"]
            with self.subTest(row=entry["row"], operation=name):
                key = entry.get("document", name)
                method = self.methods[key]
                document = parse((ROOT / "shiphero_service/queries" / f"{key}.graphql").read_text("utf-8-sig"))
                operation = next(d for d in document.definitions if isinstance(d, OperationDefinitionNode))
                fragments = {d.name.value: d for d in document.definitions if isinstance(d, FragmentDefinitionNode)}
                root = self.definitions[entry.get("definition_key", name)]
                field, = operation.selection_set.selections
                self.assertEqual({a.name.value for a in field.arguments or ()}, {a["name"] for a in root.get("args", [])}, name)
                variables = {v.variable.name.value: print_ast(v.type) for v in operation.variable_definitions or ()}
                self.variable_types = variables
                self.assertEqual(operation.operation.value, entry["kind"], name)
                for argument in field.arguments or ():
                    spec = next(a for a in root["args"] if a["name"] == argument.name.value)
                    actual = variables[argument.value.name.value]
                    self.assertIn(actual, (spec["type"], spec["type"] + "!"), f"{name}.{argument.name.value}")
                response = method.output_type.fields_by_name["data"].message_type.fields_by_name[name].message_type
                self.check_output(field.selection_set, response, named_type(root["return_type"]), fragments, name)
                self.includes_tree(entry["expanded_fields"], self.selection_tree(operation.selection_set, fragments), name)
                for example in entry.get("examples_fields", []):
                    self.includes_tree(example, self.selection_tree(operation.selection_set, fragments), name)
                request_class = getattr(service, method.name + "RequestSerializer", None)
                request = request_class() if request_class else None
                for variable in operation.variable_definitions or ():
                    key = variable.variable.name.value
                    proto_field = method.input_type.fields_by_name[key]
                    if proto_field.message_type:
                        self.check_input(named_type(print_ast(variable.type)), proto_field.message_type, request.fields[key], key, set())
                    else:
                        self.scalar_type(named_type(print_ast(variable.type)), proto_field, key)

    def test_service_layers_and_documented_requests(self):
        """逐接口检查异步调用、校验后的入参和手册示例，示例不执行网络请求。"""
        service_source = Path(service.__file__).read_text("utf-8-sig")
        methods = {node.name: ast.get_source_segment(service_source, node)
                   for node in ast.walk(ast.parse(service_source)) if isinstance(node, ast.AsyncFunctionDef)}
        examples = {}
        for block in re.findall(r"```python\s*\n(.*?)```", (ROOT / "docs/API.md").read_text("utf-8"), re.S):
            parsed = ast.parse(block)
            parents = {id(child): parent for parent in ast.walk(parsed) for child in ast.iter_child_nodes(parent)}
            for node in ast.walk(parsed):
                if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and isinstance(node.func.value, ast.Name) and node.func.value.id == "pb"
                        and node.func.attr.endswith("Request")):
                    continue
                values = {}
                literal = True
                parent = parents.get(id(node))
                via_json = (isinstance(parent, ast.Call) and isinstance(parent.func, ast.Name)
                            and parent.func.id == "ParseDict" and len(parent.args) == 2 and parent.args[1] is node)
                if via_json:
                    values = ast.literal_eval(parent.args[0])
                for keyword in node.keywords:
                    try:
                        value = ast.literal_eval(keyword.value)
                    except ValueError:
                        # 组合示例使用前次响应中的 ID 或游标；各接口另有完整的字面量示例。
                        literal = False
                        break
                    if keyword.arg is None:
                        values.update(value)
                    else:
                        values[keyword.arg] = value
                if literal:
                    examples.setdefault(node.func.attr, []).append((values, via_json))
        for entry in self.snapshot["operations"]:
            method = self.methods[entry.get("document", entry["name"])]
            with self.subTest(row=entry["row"], operation=entry["name"]):
                source = methods[method.name]
                self.assertRegex(source, r"await \w+Process\(\)\.\w+\(")
                self.assertIn("instance=result).amessage", source)
                self.assertNotIn("response.is_valid", source)
                if method.input_type.full_name == "google.protobuf.Empty":
                    continue
                self.assertIn("is_valid(raise_exception=True)", source)
                self.assertIn("validated_data", source)
                request_class = getattr(service, method.name + "RequestSerializer")
                self.assertIn(method.input_type.name, examples)
                for values, via_json in examples[method.input_type.name]:
                    message_class = getattr(pb, method.input_type.name)
                    request = ParseDict(values, message_class()) if via_json else message_class(**values)
                    serializer = (request_class(data=request_values(request))
                                  if issubclass(request_class, MutationInput) else request_class(message=request))
                    self.assertTrue(serializer.is_valid(), serializer.errors)

    @staticmethod
    def payload(descriptor, empty=False, nulls=False):
        result = {}
        for field in descriptor.fields:
            if field.name == "meta" and field.message_type and field.message_type.name == "ForwardMetaResponse":
                # 此处只构造官方 GraphQL 业务树，公共转发信封另按独立契约检查。
                continue
            if field.message_type:
                value = {"values": [None, False, 0]} if field.message_type.full_name == "google.protobuf.Value" else OfficialContractTests.payload(field.message_type, empty, nulls)
            else:
                value = {5: 0, 3: 9223372036854775806, 8: False, 1: 1.2345678901234567}.get(field.type, "" if empty else "sample")
                if nulls and not field.is_repeated:
                    value = None
            result[field.name] = ([] if empty else [value]) if field.is_repeated else value
        return result

    def test_all_selected_fields_survive_serialization(self):
        """覆盖所有绿色 API 的完整响应树，检查默认值 presence、大整数及嵌套数组。"""
        for entry in self.snapshot["operations"]:
            method = self.methods[entry.get("document", entry["name"])]
            response_class = getattr(service, method.name + "ResponseSerializer")
            for empty, nulls in ((False, False), (True, False), (False, True)):
                with self.subTest(operation=entry["name"], empty=empty, nulls=nulls):
                    source = self.payload(method.output_type, empty, nulls)
                    source["code"] = 0
                    actual = response_class(instance=source).message
                    expected = ParseDict(source, type(actual)())
                    self.assertEqual(actual, expected)

    def test_float_input_rejects_nonfinite_values(self):
        """GraphQL Float 只接受有限双精度数值，不能把 NaN 或 Infinity 发给上游。"""
        from rest_framework.exceptions import ValidationError
        from shiphero_service.serializers.serializer_order import DoubleField

        field = DoubleField(allow_null=True)
        for value in (0.0, 1.2345678901234567, -1.2345678901234567, None):
            self.assertEqual(field.run_validation(value), value)
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                field.run_validation(value)

