from app.schemas.instrument import (
    Instrument,
    InstrumentCreate,
    InstrumentUpdate,
)


class InstrumentRepository:
    def __init__(self) -> None:
        self._instruments: dict[int, Instrument] = {}
        self._next_id: int = 1

    def get_all(self) -> list[Instrument]:
        return list(self._instruments.values())

    def get_by_id(self, instrument_id: int) -> Instrument | None:
        return self._instruments.get(instrument_id)

    def get_by_symbol_and_exchange(
        self,
        symbol: str,
        exchange: str,
    ) -> Instrument | None:
        for instrument in self._instruments.values():
            if (
                instrument.symbol == symbol
                and instrument.exchange == exchange
            ):
                return instrument

        return None

    def create(self, data: InstrumentCreate) -> Instrument:
        instrument = Instrument(
            id=self._next_id,
            **data.model_dump(),
        )

        self._instruments[instrument.id] = instrument
        self._next_id += 1

        return instrument

    def update(
        self,
        instrument_id: int,
        data: InstrumentUpdate,
    ) -> Instrument | None:
        if instrument_id not in self._instruments:
            return None

        instrument = Instrument(
            id=instrument_id,
            **data.model_dump(),
        )

        self._instruments[instrument_id] = instrument

        return instrument


    def delete(self, instrument_id: int) -> bool:
        return self._instruments.pop(instrument_id, None) is not None
    