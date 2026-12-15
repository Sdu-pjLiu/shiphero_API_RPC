"""逐文件核对 RPC 请求和完整响应树，不依赖模拟数据中恰好出现的字段。"""
from pathlib import Path
from unittest import TestCase

from graphql import FragmentSpreadNode, InlineFragmentNode, ListTypeNode, NonNullTypeNode, OperationDefinitionNode, parse

from shiphero_service.grpc import shiphero_service_pb2 as pb


class OperationContractTests(TestCase):
    def test_rpc_documents(self):
        methods = pb.DESCRIPTOR.services_by_name["ShipHeroRpcController"].methods
        operations = {}
        for method in methods:
            data = method.output_type.fields_by_name["data"].message_type
            root, = [f for f in data.fields if f.name not in {"request_id", "meta"}]
            key = ("query_node" if method.name == "GetNode" else "mutation_node") if root.name == "node" else root.name
            self.assertNotIn(key, operations)
            operations[key] = (method.input_type, data)

        files = {p.stem: p for p in (Path(__file__).parent / "queries").glob("*.graphql")}
        self.assertEqual(files.keys(), operations.keys())
        for name, path in sorted(files.items()):
            with self.subTest(operation=name):
                request, response = operations[name]
                definitions = parse(path.read_text("utf-8-sig")).definitions
                operation, = [d for d in definitions if isinstance(d, OperationDefinitionNode)]
                fragments = {d.name.value: d for d in definitions if d is not operation}
                variables = {v.variable.name.value: v.type for v in operation.variable_definitions or ()}
                self.assertEqual(set(variables), set(request.fields_by_name) - {"null_fields", "empty_lists"})
                for key, node in variables.items():
                    if isinstance(node, NonNullTypeNode):
                        node = node.type
                    self.assertEqual(request.fields_by_name[key].is_repeated, isinstance(node, ListTypeNode), key)
                self.check_selection(operation.selection_set, response, fragments, name, gateway=True)

    def check_selection(self, selection, message, fragments, path, gateway=False):
        """跟随实际引用检查每个嵌套对象，包括直接写在根节点里的字段。"""
        fields = {}
        def selections(nodes):
            for item in nodes:
                if isinstance(item, InlineFragmentNode):
                    yield from selections(item.selection_set.selections)
                else:
                    yield item

        for item in selections(selection.selections):
            if isinstance(item, FragmentSpreadNode):
                fragment = fragments[item.name.value]
                # 同构选择集可以共用已存在的消息；字段树及官方类型另行完整核对。
                self.check_selection(fragment.selection_set, message, fragments, path)
                continue
            fields[(item.alias or item.name).value] = item
        if fields:
            extra = {"request_id", "meta"} if gateway else set()
            self.assertEqual(set(fields), set(message.fields_by_name) - extra, path)
        for name, field in fields.items():
            child = message.fields_by_name[name].message_type
            nested = child is not None and child.full_name != "google.protobuf.Value"
            self.assertEqual(nested, field.selection_set is not None, f"{path}.{name}")
            if nested:
                self.check_selection(field.selection_set, child, fragments, f"{path}.{name}")
