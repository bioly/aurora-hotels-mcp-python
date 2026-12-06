
"""Automated tests for the health REST endpoint."""

from fastapi.testclient import TestClient

from aurora_hotels.main import create_app


def test_health_returns_http_200() -> None:
    """Verify that the health endpoint is available."""

    # Arrange: create an independent application instance.
    with TestClient(create_app()) as client:

        # Act: execute an HTTP GET request.
        response = client.get("/health")

        # Assert: verify the HTTP status code.
        assert response.status_code == 200


def test_health_returns_expected_body() -> None:
    """Verify the health endpoint response contract."""

    with TestClient(create_app()) as client:
        response = client.get("/health")

        assert response.json() == {
            "status": "UP",
            "service": "aurora-hotels",
        }


def test_unknown_endpoint_returns_http_404() -> None:
    """Verify standard HTTP error handling."""

    with TestClient(create_app()) as client:
        response = client.get("/unknown")

        assert response.status_code == 404


def test_openapi_contains_health_endpoint() -> None:
    """Verify that the endpoint is documented."""

    with TestClient(create_app()) as client:
        response = client.get("/openapi.json")

        assert response.status_code == 200
        assert "/health" in response.json()["paths"]
