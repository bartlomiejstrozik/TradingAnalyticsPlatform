from fastapi import APIRouter, HTTPException, status

from app.repositories.instrument_repository import InstrumentRepository
from app.schemas.instrument import Instrument, InstrumentCreate, InstrumentUpdate
from app.services.instrument_service import (
    InstrumentAlreadyExistsError,
    InstrumentNotFoundError,
    InstrumentService,
)

router = APIRouter(
    prefix="/instruments",
    tags=["Instruments"],
)

repository = InstrumentRepository()
service = InstrumentService(repository)


@router.get(
    "",
    response_model=list[Instrument],
)
def get_instruments() -> list[Instrument]:
    return service.get_all()


@router.get(
    "/{instrument_id}",
    response_model=Instrument,
)
def get_instrument(instrument_id: int) -> Instrument:
    try:
        return service.get_by_id(instrument_id)

    except InstrumentNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc


@router.post(
    "",
    response_model=Instrument,
    status_code=status.HTTP_201_CREATED,
)
def create_instrument(data: InstrumentCreate) -> Instrument:
    try:
        return service.create(data)

    except InstrumentAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.put(
    "/{instrument_id}",
    response_model=Instrument,
    status_code=status.HTTP_200_OK,
)
def update_instrument(
    instrument_id: int,
    data: InstrumentUpdate,
) -> Instrument:
    # TODO: Implement endpoint
    ...