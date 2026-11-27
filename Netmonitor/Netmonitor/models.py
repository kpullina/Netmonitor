
from dataclasses import dataclass
from math import isfinite


@dataclass
class CellData:
    radio_type: str
    mcc: int
    mnc: int
    lac: int
    cid: int

    def is_valid(self):
        return (
            100 <= self.mcc <= 999
            and 0 <= self.mnc <= 32767
            and 0 <= self.lac <= 16777215
            and 0 <= self.cid <= 68719476735
        )


@dataclass
class Geolocation:
    latitude: float
    longitude: float
    accuracy: int

    def is_valid(self):
        return (
            isfinite(self.latitude)
            and isfinite(self.longitude)
            and -90 <= self.latitude <= 90
            and -180 <= self.longitude <= 180
            and self.accuracy >= 0
        )
