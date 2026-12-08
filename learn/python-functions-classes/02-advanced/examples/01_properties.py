"""Properties keep an attribute's syntax while running code on access."""

class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius  # the setter runs during construction

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        value = float(value)
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32

    @classmethod
    def from_fahrenheit(cls, value: float) -> "Temperature":
        return cls((float(value) - 32) * 5 / 9)

    @staticmethod
    def unit() -> str:
        return "C"


warm = Temperature(25)
print("celsius:", warm.celsius)
print("computed fahrenheit:", round(warm.fahrenheit, 1))

# Assignment goes through the setter, so validation cannot be bypassed.
warm.celsius = 30
print("updated:", warm.celsius, round(warm.fahrenheit, 1))

try:
    warm.celsius = -300
except ValueError as exc:
    print("rejected:", exc)

# A property without a setter is read-only.
try:
    warm.fahrenheit = 100
except AttributeError as exc:
    print("read-only:", exc)

# A classmethod receives the class and can build instances another way.
freezing = Temperature.from_fahrenheit(32)
print("from fahrenheit:", freezing.celsius, type(freezing).__name__)

# A staticmethod receives neither self nor cls.
print("unit:", Temperature.unit(), warm.unit())

print("property object:", type(Temperature.celsius).__name__)
print("instance dict:", warm.__dict__)
