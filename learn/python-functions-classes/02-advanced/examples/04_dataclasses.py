"""dataclass writes the boilerplate methods a value class usually needs."""

from dataclasses import FrozenInstanceError, asdict, dataclass, field, replace


@dataclass(frozen=True, slots=True)
class Endpoint:
    path: str
    methods: tuple[str, ...] = ("GET",)
    headers: dict[str, str] = field(default_factory=dict)
    retries: int = 2

    def __post_init__(self) -> None:
        if not self.path.startswith("/"):
            raise ValueError("path must start with /")
        if self.retries < 0:
            raise ValueError("retries cannot be negative")

    @property
    def label(self) -> str:
        return f"{','.join(self.methods)} {self.path}"


health = Endpoint("/health")
print("repr:", health)
print("label:", health.label)
print("equality:", health == Endpoint("/health"))
print("different:", health == Endpoint("/ready"))

# replace() builds a new object, keeping fields not mentioned.
cached = replace(health, retries=0, methods=("GET", "HEAD"))
print("replaced:", cached)

# asdict() is a recursive conversion to built-in containers.
print("asdict:", asdict(cached))

# frozen blocks attribute assignment...
try:
    health.retries = 5
except FrozenInstanceError as exc:
    print("frozen:", exc)

# ...but it does not deep-freeze mutable field values.
health.headers["X-Trace"] = "on"
print("mutable field still mutable:", health.headers)

# __post_init__ runs for every construction path, including replace().
try:
    Endpoint("health")
except ValueError as exc:
    print("validation:", exc)

# slots=True removes the instance __dict__.
print("has __dict__:", hasattr(health, "__dict__"))
print("slots:", Endpoint.__slots__)
