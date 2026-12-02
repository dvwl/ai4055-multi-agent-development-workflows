import os
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from database_context.main import app, get_provider
from database_context.providers import FixtureProvider


class MissingDdlAuthenticationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.env = patch.dict(os.environ, {"TOOL_API_KEY": "test-only-key", "SCHEMA_SOURCE": "fixture"})
        self.env.start()
        app.dependency_overrides[get_provider] = FixtureProvider
        self.client = TestClient(app)

    def tearDown(self) -> None:
        app.dependency_overrides.clear()
        self.env.stop()

    def test_ddl_requires_api_key(self) -> None:
        response = self.client.get("/schema/tables/customers/ddl")

        self.assertEqual(401, response.status_code)


if __name__ == "__main__":
    unittest.main()
