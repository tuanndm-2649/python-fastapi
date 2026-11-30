from fastapi.testclient import TestClient

from demo_fastapi.constants.app import DEFAULT_CORS_ORIGINS


def test_cors_preflight_allows_frontend_origin(client: TestClient) -> None:
    response = client.options(
        "/api/tags",
        headers={
            "Origin": DEFAULT_CORS_ORIGINS,
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == DEFAULT_CORS_ORIGINS
