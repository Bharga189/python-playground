"""Inheritance shares behavior; super() follows the method resolution order."""

class Named:
    def __init__(self, name: str, **kwargs) -> None:
        self.name = name
        super().__init__(**kwargs)


class Logged(Named):
    def __init__(self, log: list[str], **kwargs) -> None:
        self.log = log
        super().__init__(**kwargs)

    def record(self, message: str) -> None:
        self.log.append(message)


class Timed(Named):
    def __init__(self, clock, **kwargs) -> None:
        self.clock = clock
        super().__init__(**kwargs)


class Service(Logged, Timed):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)

    def run(self) -> int:
        self.record(f"{self.name} ran")
        return self.clock()


print("MRO:", [cls.__name__ for cls in Service.__mro__])

service = Service(name="api", log=[], clock=lambda: 42)
print("built:", service.name, service.log, service.run())
print("is Named:", isinstance(service, Named))
print("exact type:", type(service).__name__)

# An override can extend the parent instead of replacing it.
class AuditedService(Service):
    def run(self) -> int:
        result = super().run()
        self.record(f"{self.name} audited")
        return result


audited = AuditedService(name="billing", log=[], clock=lambda: 7)
print("audited result:", audited.run())
print("audit log:", audited.log)

# Abstract classes declare required methods and cannot be instantiated.
from abc import ABC, abstractmethod


class Handler(ABC):
    @abstractmethod
    def handle(self, event: str) -> str:
        """Return a response for event."""


class EchoHandler(Handler):
    def handle(self, event: str) -> str:
        return f"echo: {event}"


print("concrete handler:", EchoHandler().handle("ping"))
try:
    Handler()
except TypeError as exc:
    print("abstract rejection:", exc)
