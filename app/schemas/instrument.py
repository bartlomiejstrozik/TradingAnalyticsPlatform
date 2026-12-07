from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class AssetType(StrEnum):
    STOCK = "stock"
    ETF = "etf"
    CRYPTO = "crypto"
    FOREX = "forex"
    COMMODITY = "commodity"
    INDEX = "index"


class InstrumentBase(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    symbol: str = Field(
        min_length=1,
        max_length=20,
        pattern=r"^[A-Z0-9._/-]+$",
    )

    name: str = Field(
        min_length=1,
        max_length=150,
    )

    asset_type: AssetType

    currency: str = Field(
        pattern=r"^[A-Z]{3}$",
    )

    exchange: str = Field(
        min_length=1,
        max_length=50,
    )


class InstrumentCreate(InstrumentBase):
    pass


class InstrumentUpdate(InstrumentBase):
    pass


class Instrument(InstrumentBase):
    id: int = Field(gt=0)