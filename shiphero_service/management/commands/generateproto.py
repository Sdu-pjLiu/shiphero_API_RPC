"""生成四字段应答，并永久保留已移除根字段的编号。"""

import re
from pathlib import Path

from django_socio_grpc.management.commands.generateproto import (
    Command as GenerateCommand,
)


class Command(GenerateCommand):  # type: ignore[misc]  # 框架未提供类型声明
    def check_or_write(self, file: Path, proto: str, app_name: str) -> None:
        """业务字段沿用框架编号，公共根字段固定为 1、2、4、6。"""

        def response(match: re.Match[str]) -> str:
            body = match[2]
            fields = re.findall(r"^    optional \S+ (\w+) = \d+;", body, re.MULTILINE)
            if set(fields) != {"code", "msg", "data", "count"}:
                return match[0]
            for name, number in (("code", 1), ("msg", 2), ("data", 4), ("count", 6)):
                body = re.sub(rf"(\b{name} = )\d+(;)", rf"\g<1>{number}\2", body)
            count_match = re.search(
                r"^    optional \S+ count = 6;\n?", body, re.MULTILINE
            )
            assert count_match is not None
            count = count_match[0]
            body = body.replace(count, "").rstrip() + "\n" + count.rstrip()
            return match[1] + "\n    reserved 3, 5;" + body + "\n}"

        proto = re.sub(
            r"(message \w+Response \{)(\n.*?)(?:\n\})", response, proto, flags=re.DOTALL
        )
        super().check_or_write(file, proto, app_name)
