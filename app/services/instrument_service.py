from app.repositories.instrument_repository import InstrumentRepository
from app.schemas.instrument import (
    Instrument,
    InstrumentCreate,
    InstrumentUpdate,
)


class InstrumentNotFoundError(Exception):
    pass


class InstrumentAlreadyExistsError(Exception):
    pass


class InstrumentService:
    def __init__(self, repository: InstrumentRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[Instrument]:
        return self._repository.get_all()

    def get_by_id(self, instrument_id: int) -> Instrument:
        instrument = self._repository.get_by_id(instrument_id)

        if instrument is None:
            raise InstrumentNotFoundError(
                f"Instrument {instrument_id} not found"
            )

        return instrument

    def create(self, data: InstrumentCreate) -> Instrument:
        existing = self._repository.get_by_symbol_and_exchange(
            data.symbol,
            data.exchange,
        )

        if existing is not None:
            raise InstrumentAlreadyExistsError(
                f"{data.symbol} already exists on {data.exchange}"
            )

        return self._repository.create(data)

    def update(
        self,
        instrument_id: int,
        data: InstrumentUpdate,
    ) -> Instrument:

        self.get_by_id(instrument_id)

        existing = self._repository.get_by_symbol_and_exchange(
            data.symbol,
            data.exchange,
        )

        if existing is not None and existing.id != instrument_id:
            raise InstrumentAlreadyExistsError(
                f"{data.symbol} already exists on {data.exchange}"
            )

        updated = self._repository.update(instrument_id, data)

        if updated is None:
            raise InstrumentNotFoundError(
                f"Instrument {instrument_id} not found"
            )

        return updated


    def delete(self, instrument_id: int) -> Instrument | None:
        instrument = self._repository.get_by_id(instrument_id)
        
        if instrument is None:
            raise InstrumentNotFoundError(
                f"Instrument {instrument_id} not found"
            )

        return self._repository.delete(instrument_id)