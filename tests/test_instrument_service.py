import pytest

from app.repositories.instrument_repository import InstrumentRepository
from app.schemas.instrument import (
    AssetType,
    InstrumentCreate,
    InstrumentUpdate,
)
from app.services.instrument_service import (
    InstrumentAlreadyExistsError,
    InstrumentNotFoundError,
    InstrumentService,
)


@pytest.fixture
def repository() -> InstrumentRepository:
    return InstrumentRepository()


@pytest.fixture
def service(repository: InstrumentRepository) -> InstrumentService:
    return InstrumentService(repository)


@pytest.fixture
def instrument_data() -> InstrumentCreate:
    return InstrumentCreate(
        symbol="AAPL",
        name="Apple Inc.",
        asset_type=AssetType.STOCK,
        currency="USD",
        exchange="NASDAQ",
    )


def test_update_instrument(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    update_data = InstrumentUpdate(
        symbol="AAPL",
        name="Apple Incorporated",
        asset_type=AssetType.STOCK,
        currency="USD",
        exchange="NASDAQ",
    )

    # Act
    updated = service.update(created.id, update_data)

    # Assert
    assert updated.id == created.id
    assert updated.name == "Apple Incorporated"
    assert updated.symbol == "AAPL"
    assert service.get_by_id(created.id) == updated
    assert len(service.get_all()) == 1


def test_update_nonexistent_instrument(
        service: InstrumentService,
        instrument_data: InstrumentCreate,
    ) -> None:

    update_data = InstrumentUpdate(
        **instrument_data.model_dump()
    )

    with pytest.raises(
        InstrumentNotFoundError,
        match="Instrument 999 not found",
    ):
        service.update(999, update_data)


def test_update_symbol(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    update_data = InstrumentUpdate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT",
        }
    )

    # Act
    updated = service.update(created.id, update_data)

    # Assert – check updated fields
    assert updated.symbol == "MSFT"

    # Check if the ID remains unchanged
    assert updated.id == created.id

    # Check if the other fields remain unchanged
    assert updated.name == created.name
    assert updated.currency == created.currency
    assert updated.exchange == created.exchange
    assert updated.asset_type == created.asset_type

    # Check the number of instruments
    assert len(service.get_all()) == 1

    # Check if the updated instrument is stored
    assert service.get_by_id(created.id) == updated


def test_update_duplicate_instrument(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    second_data = InstrumentCreate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT",
            "name": "Microsoft Corporation",
        }
    )

    service.create(second_data)

    update_data = InstrumentUpdate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT",
        }
    )

    # Act & Assert
    with pytest.raises(
        InstrumentAlreadyExistsError,
        match=f"{update_data.symbol} already exists on {update_data.exchange}",
    ):
        service.update(created.id, update_data)

    assert len(service.get_all()) == 2
    assert service.get_by_id(created.id).symbol == "AAPL"


def test_failed_update_preserves_original_data(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    original = created.model_dump()
    
    second_data = InstrumentCreate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT"
        }
    )
    
    service.create(second_data)
    
    update_data = InstrumentUpdate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT",
            "name": "Apple Incorporated"
        }
    )
    
    # Act & Assert
    with pytest.raises(
        InstrumentAlreadyExistsError,
        match=f"{update_data.symbol} already exists on {update_data.exchange}",
    ):
        service.update(created.id, update_data)
    
    assert len(service.get_all()) == 2
    assert service.get_by_id(created.id).model_dump() == original


def test_update_same_symbol_different_exchange(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    second_data = InstrumentCreate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT"
        }
    )
        
    second = service.create(second_data)
        
    update_data = InstrumentUpdate(
        **{
            **instrument_data.model_dump(),
            "symbol": "MSFT",
            "exchange": "USDF"
        }
    )
    
    updated = service.update(created.id, update_data)
    
    assert updated.id == created.id
    assert len(service.get_all()) == 2

    updated_record = service.get_by_id(created.id)
    second_record = service.get_by_id(second.id)

    assert (updated_record.symbol, updated_record.exchange) == ("MSFT", "USDF")
    assert (second_record.symbol, second_record.exchange) == ("MSFT", "NASDAQ")


def test_delete_instrument(
    service: InstrumentService,
    instrument_data: InstrumentCreate,
) -> None:

    # Arrange
    created = service.create(instrument_data)

    # Act
    service.delete(created.id)

    # Assert
    with pytest.raises(InstrumentNotFoundError):
        service.get_by_id(created.id)

    assert service.get_all() == []


def test_delete_nonexistent_instrument(
    service: InstrumentService,
) -> None:
    # Arrange
    missing_id = 1

    # Act & Assert
    with pytest.raises(
        InstrumentNotFoundError,
        match=rf"^Instrument {missing_id} not found$",
    ):
        service.delete(missing_id)
    