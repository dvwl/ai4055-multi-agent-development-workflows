---
layout: default
title: "FastAPI primer: follow one request"
permalink: /exercises/module-4/fastapi-primer/
parent: "Module 4: Copilot Extensibility Architecture"
nav_order: 0
---

# FastAPI primer: follow one request

This short tutorial is for Python developers who have not used FastAPI. You do not need to know the framework before Modules 4–6. The course demo uses FastAPI to expose a few local, read-only schema operations over HTTP; the MCP server is a separate process that calls those API routes.

## 1. An API route is a Python function connected to an HTTP path

In `demos/module-4-6-python/database_context/main.py`, the app is created once:

```python
app = FastAPI(title="AI4055 Schema Context API", version="1.0.0")
```

A decorator registers a Python function to handle a request. `GET` is the HTTP method, and the string is the URL path. Curly braces mark a value read from the path:

```python
@app.get("/schema/tables/{table_name}/columns", dependencies=[Depends(require_tool_key)])
def get_columns(table_name: str, provider: Any = Depends(get_provider)) -> dict[str, Any]:
    return _call(lambda: provider.get_columns(table_name))
```

For `GET /schema/tables/orders/columns`, FastAPI passes `"orders"` as `table_name`. The handler returns a Python dictionary, which FastAPI serializes as a JSON response. The type annotations help describe the function; the response here is still an ordinary dictionary.

## 2. `Depends` supplies checks and services

`Depends(require_tool_key)` tells FastAPI to run the API-key check before the handler. It is a request dependency, not a call to MySQL. If the key is missing or incorrect, `require_tool_key` raises `HTTPException`, so the handler does not run.

`provider: Any = Depends(get_provider)` asks FastAPI to call `get_provider` and pass its result into the handler. The demo chooses either `FixtureProvider` or `MySQLProvider` based on local settings. This keeps HTTP routing separate from the source of schema metadata.

The simplified request flow is:

```text
HTTP GET → API-key dependency → route function → injected provider → JSON response
```

The provider checks the table allowlist and retrieves metadata. The route does not accept SQL from the caller.

## 3. Errors become HTTP responses

The provider can raise `TableUnavailable` for a table that is not approved. `_call` translates it to an HTTP 404 with a safe message. Missing MySQL settings or unavailable schema sources become HTTP 503 responses, with diagnostic details logged by the API rather than returned to the caller. FastAPI handles `HTTPException` as an HTTP response instead of a successful JSON result.

## 4. Try the API without writing a client

The demo README explains how to start the API on `127.0.0.1:8000` in fixture mode. Open `http://127.0.0.1:8000/docs` to see the routes and try requests interactively. `/health` checks that the process is running; it does not verify the schema provider. Schema routes are intended to require the `X-API-Key` header; the later security challenge asks you to verify this behavior across the routes.

Tests use FastAPI's `TestClient` to send HTTP requests directly to the app without starting a network server. In `tests/test_api.py`, `setUp` overrides `get_provider` with `FixtureProvider`, so tests use deterministic synthetic metadata:

```python
response = self.client.get(
    "/schema/tables/orders/constraints",
    headers={"X-API-Key": "test-only-key"},
)
self.assertEqual(200, response.status_code)
```

The test key is synthetic and local to tests; never use it as a real credential.

The Modules 4–6 schema API intentionally uses **GET-only routes** because it exposes read-only schema metadata. The in-memory fixture is a data source for those reads; it is not a CRUD store, and the API does not change it with POST, PUT, PATCH, or DELETE.

## Guided code walk-through

Open `database_context/main.py`, `providers.py`, and `tests/test_api.py`. Trace the `orders` constraints request from URL to response, and point out the route, authentication dependency, provider dependency, allowlist check, and test assertion.

At this step, paste into Copilot Chat:

```text
I am new to FastAPI. Trace `GET /schema/tables/orders/constraints` through `demos/module-4-6-python/database_context/main.py`, `providers.py`, and `tests/test_api.py`. Explain in beginner-friendly terms what the `@app.get` decorator registers, how FastAPI supplies `table_name`, what each `Depends(...)` does, where the fixture provider handles the request, how errors become HTTP responses, and how `TestClient` checks the result. Cite each explanation with the file path. Do not edit files or assume I know FastAPI.
```

Then explain the path yourself without reading the prompt. Continue with [Module 4's integration-pattern lab](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/choose-integration-pattern/) and the [Module 5 API walkthrough](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-5/run-schema-api/).

## Optional stretch: try CRUD with an in-memory collection

If you want to practice HTTP write methods, keep that experiment separate from the read-only schema API. Ask Copilot to create a tiny teaching-only app under `demos/module-4-6-python/crud-stretch/` that uses an in-memory collection for simple items. Include `GET` (list/read), `POST` (create), `PUT` or `PATCH` (update), and `DELETE`, plus focused `TestClient` tests. Do not change `database_context/`, the MCP server, or its security boundaries. The collection resets when the process restarts; it is not persistent storage.

Paste this prompt when you reach the stretch:

```text
Create an optional, teaching-only FastAPI CRUD example under `demos/module-4-6-python/crud-stretch/`, separate from the read-only `database_context` API. Use a small in-memory Python collection of synthetic items; do not add MySQL, SQLite, JSON/CSV persistence, dependencies, authentication secrets, or network access. Implement GET list/read, POST create, PUT or PATCH update, and DELETE, with clear status codes and basic input validation. Add focused `unittest` tests using FastAPI `TestClient` for success and missing-item/invalid-input cases; ensure tests reset the in-memory collection. First show the files and plan and wait for approval. After approval, change only files under `crud-stretch/`, run the focused tests, and explain that data is lost when the process restarts. Do not modify the Modules 4–6 schema API or MCP server.
```

This stretch illustrates HTTP methods only. Do not connect it to the schema API or treat its in-memory collection as a database.
