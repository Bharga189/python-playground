"""A class bundles state and behavior; each instance has its own state."""

class Account:
    kind = "checking"  # class attribute, shared unless shadowed

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def __repr__(self) -> str:
        return f"Account(owner={self.owner!r}, balance={self.balance:.2f})"


first = Account("Ada")
second = Account("Grace", 10.0)
print(first)
print(second)

# __init__ ran for each object; the instances are independent.
first.deposit(5.0)
print("after deposit:", first)
print("second untouched:", second)

# Class attributes are visible through every instance.
print("class attribute:", Account.kind, first.kind, second.kind)
Account.kind = "account"
print("changed on class:", first.kind)

# Assignment on an instance creates an instance attribute that shadows the class.
second.kind = "savings"
print("second kind:", second.kind)
print("class still:", Account.kind)
print("first still sees class:", first.kind)

# Validation runs on every construction.
try:
    Account("Linus", -1.0)
except ValueError as exc:
    print("rejected:", exc)

try:
    first.deposit(0)
except ValueError as exc:
    print("rejected:", exc)

# Identity and equality are different things by default.
copy = first
print("same object:", copy is first)
print("distinct objects:", Account("Ada") is Account("Ada"))
print("default equality:", Account("Ada") == Account("Ada"))
