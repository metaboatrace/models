from datetime import date
from typing import Any

import pytest
from pydantic import ValidationError

from metaboatrace.models.boat import BoatPerformance, MotorPerformance, StadiumTelCode


@pytest.mark.parametrize("model", [BoatPerformance, MotorPerformance])
@pytest.mark.parametrize(
    "quinella_rate,trio_rate,expected",
    [
        (50.0, 30.0, True),  # valid case
        (101.0, 30.0, False),  # invalid quinella_rate
        (50.0, 101.0, False),  # invalid trio_rate
    ],
)
def test_performance(
    model: type[BoatPerformance] | type[MotorPerformance],
    quinella_rate: float,
    trio_rate: float,
    expected: bool,
) -> None:
    data: dict[str, Any] = {
        "stadium_tel_code": StadiumTelCode.FUKUOKA,
        "recorded_date": date.today(),
        "number": 1,
        "quinella_rate": quinella_rate,
        "trio_rate": trio_rate,
    }

    if expected:
        performance = model(**data)
        assert performance.stadium_tel_code == data["stadium_tel_code"]
        assert performance.recorded_date == data["recorded_date"]
        assert performance.number == data["number"]
        assert performance.quinella_rate == data["quinella_rate"]
        assert performance.trio_rate == data["trio_rate"]
    else:
        with pytest.raises(ValidationError):
            model(**data)
