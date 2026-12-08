"""Solution: frozen slots dataclass with validation."""

from dataclasses import FrozenInstanceError, dataclass, field, replace


@dataclass(frozen=True, slots=True)
class Job:
    name: str
    payload: dict = field(default_factory=dict)
    attempts: int = 0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("name cannot be empty")


job = Job("send-email")
retried = replace(job, attempts=1)
print(job)
print(retried)
print("equality:", job == Job("send-email"))
assert retried.attempts == 1
assert job.attempts == 0

try:
    Job("")
except ValueError as exc:
    print("rejected:", exc)

try:
    retried.attempts = 2
except FrozenInstanceError as exc:
    print("frozen:", exc)

# payload is a mutable field: frozen prevents rebinding the attribute, not
# mutating the dict it points at.
retried.payload["queued"] = True
print("payload still mutable:", retried.payload)
