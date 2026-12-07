import pytest
from fastapi.testclient import TestClient

from app.api.v1 import instruments
from app.main import app
from app.repositories.instrument_repository import InstrumentRepository
from app.services.instrument_service import InstrumentService


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    repository = InstrumentRepository()

    monkeypatch.setattr(
        instruments,
        "service",
        InstrumentService(repository),
    )

    return TestClient(app)


@pytest.fixture
def instrument_data() -> dict[str, str]:
    return {
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "asset_type": "stock",
        "currency": "USD",
        "exchange": "NASDAQ",
    }


def test_get_empty_instruments(client: TestClient) -> None:
    response = client.get("/api/v1/instruments")

    assert response.status_code == 200
    assert response.json() == []


def test_create_instrument(
    client: TestClient,
    instrument_data: dict[str, str],
) -> None:
    response = client.post(
        "/api/v1/instruments",
        json=instrument_data,
    )

    assert response.status_code == 201
    assert response.json()["id"] == 1
    assert response.json()["symbol"] == "AAPL"


def test_get_nonexistent_instrument(
    client: TestClient,
) -> None:
    response = client.get("/api/v1/instruments/999")

    assert response.status_code == 404


def test_duplicate_instrument(
    client: TestClient,
    instrument_data: dict[str, str],
) -> None:
    client.post(
        "/api/v1/instruments",
        json=instrument_data,
    )

    response = client.post(
        "/api/v1/instruments",
        json=instrument_data,
    )

    assert response.status_code == 409


def test_invalid_currency(
    client: TestClient,
    instrument_data: dict[str, str],
) -> None:
    instrument_data["currency"] = "US"

    response = client.post(
        "/api/v1/instruments",
        json=instrument_data,
    )

    assert response.status_code == 409


def test_invalid_currency(
    client: TestClient,
    instrument_data: dict[str, str],
) -> None:
    instrument_data["currency"] = "US"

    response = client.post(
        "/api/v1/instruments",
        json=instrument_data,
    )

    assert response.status_code == 422
    