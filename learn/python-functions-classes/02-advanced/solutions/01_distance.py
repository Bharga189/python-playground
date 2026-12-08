"""Solution: property validation, computed property, classmethod factory."""

class Distance:
    def __init__(self, meters: float) -> None:
        self.meters = meters  # goes through the setter

    @property
    def meters(self) -> float:
        return self._meters

    @meters.setter
    def meters(self, value: float) -> None:
        value = float(value)
        if value < 0:
            raise ValueError("distance cannot be negative")
        self._meters = value

    @property
    def kilometers(self) -> float:
        return self._meters / 1000

    @classmethod
    def from_km(cls, value: float) -> "Distance":
        return cls(float(value) * 1000)


trip = Distance.from_km(1.5)
print("meters:", trip.meters)
print("kilometers:", trip.kilometers)
assert trip.meters == 1500.0

try:
    Distance(-1)
except ValueError as exc:
    print("rejected:", exc)

try:
    trip.kilometers = 3
except AttributeError as exc:
    print("read-only:", exc)
