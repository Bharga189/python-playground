"""Composition: objects hold other objects and delegate work to them."""

class Engine:
    def __init__(self, horsepower: int) -> None:
        self.horsepower = horsepower

    def start(self) -> str:
        return f"{self.horsepower}hp engine started"


class ElectricMotor:
    def __init__(self, kilowatts: int) -> None:
        self.kilowatts = kilowatts

    def start(self) -> str:
        return f"{self.kilowatts}kW motor started"


class Car:
    def __init__(self, name: str, engine) -> None:
        self.name = name
        self.engine = engine

    def start(self) -> str:
        return f"{self.name}: {self.engine.start()}"

    def replace_engine(self, engine) -> None:
        self.engine = engine

    def __repr__(self) -> str:
        return f"Car(name={self.name!r}, engine={type(self.engine).__name__})"


roadster = Car("roadster", Engine(180))
print(roadster)
print(roadster.start())

# The car only relies on start(); any object with that method works.
roadster.replace_engine(ElectricMotor(150))
print(roadster)
print(roadster.start())

# A test double is just another object with the same method.
class FakeEngine:
    def start(self) -> str:
        return "fake engine started"


roadster.replace_engine(FakeEngine())
print("with test double:", roadster.start())

# Composition keeps the pieces small and independently testable.
old_engine = roadster.engine
roadster.replace_engine(Engine(90))
print("previous engine still works:", old_engine.start())
print("car uses new engine:", roadster.start())
