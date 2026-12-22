from datetime import date
from enum import Enum
from typing import Annotated

from pydantic import BaseModel, Field, StrictInt

from .stadium import StadiumTelCode

BoatNumber = Annotated[StrictInt, Field(ge=1, le=999)]
MotorNumber = Annotated[StrictInt, Field(ge=1, le=99)]


class MotorParts(Enum):
    ELECTRICAL_SYSTEM = 1
    CARBURETOR = 2
    PISTON = 3
    PISTON_RING = 4
    CYLINDER = 5
    CRANKSHAFT = 6
    GEAR_CASE = 7
    CARRIER_BODY = 8


class BoatPerformance(BaseModel):
    stadium_tel_code: StadiumTelCode
    recorded_date: date
    number: BoatNumber
    quinella_rate: Annotated[float, Field(ge=0, le=100)] | None = None
    trio_rate: Annotated[float, Field(ge=0, le=100)] | None = None


class MotorPerformance(BaseModel):
    stadium_tel_code: StadiumTelCode
    recorded_date: date
    number: MotorNumber
    quinella_rate: Annotated[float, Field(ge=0, le=100)] | None = None
    trio_rate: Annotated[float, Field(ge=0, le=100)] | None = None
