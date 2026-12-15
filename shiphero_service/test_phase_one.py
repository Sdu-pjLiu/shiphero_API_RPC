from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import SimpleTestCase

from proj_utils.shiphero_client import ShipHeroClient


class QueryChecks(SimpleTestCase):
    def test_documents(self):
        call_command("checkgraphql", stdout=StringIO())

    def test_schema_and_syntax(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            schema = root / "schema.sdl"
            schema.write_text("type Query { order: String }")
            query = root / "order.graphql"
            with patch("shiphero_service.management.commands.checkgraphql.QUERY_DIR", root), patch(
                "shiphero_service.processes.process_query.QUERY_DIR", root
            ):
                query.write_text("{ order }")
                call_command("checkgraphql", schema=schema, stdout=StringIO())
                for invalid in (
                    "{ order(id: $missing) }",
                    "query Test($unused: String) { order }",
                    "{ order { ...Missing } }",
                    "{ order { ...A } } fragment A on Order { ...A }",
                    "{ order(id: 1, id: 2) }",
                ):
                    query.write_text(invalid)
                    with self.assertRaises(CommandError):
                        call_command("checkgraphql", stdout=StringIO())
                for invalid in ("{ missing }", "{"):
                    query.write_text(invalid)
                    with self.assertRaises(CommandError):
                        call_command("checkgraphql", schema=schema)


class TransportTests(SimpleTestCase):
    async def test_pool_and_headers(self):
        import httpx
        from proj_utils import shiphero_transport as transport

        await transport.close_client()
        requests = []

        def respond(request):
            requests.append(request)
            return httpx.Response(200, stream=httpx.ByteStream(b'{"data":{"order":{}}}'))

        client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
        with patch.object(httpx, "AsyncClient", return_value=client) as factory:
            try:
                for token in ("first", "second"):
                    await ShipHeroClient(token).execute("{ order }", {"analyze": False})
                    self.assertEqual(requests[-1].headers["Authorization"], f"Bearer {token}")
                    self.assertLessEqual(requests[-1].extensions["timeout"]["read"], 15)
                factory.assert_called_once()
                for error, code in [(httpx.ReadTimeout, 504), (httpx.ConnectError, 502)]:
                    with patch.object(client, "send", side_effect=error("offline")):
                        result = await ShipHeroClient("test").execute("{ order }", {})
                    self.assertEqual(result["code"], code)
                    self.assertEqual(result["data"]["meta"]["errors"][0]["source"], "TRANSPORT")
            finally:
                await transport.close_client()
            self.assertTrue(client.is_closed)
