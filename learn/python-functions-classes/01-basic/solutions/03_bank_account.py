"""Solution: a class that enforces its invariants."""

class BankAccount:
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

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance:.2f})"


alice = BankAccount("Ada", 100.0)
bob = BankAccount("Grace", 50.0)

alice.withdraw(40.0)
alice.deposit(10.0)
print(alice)
print(bob)
assert alice.balance == 70.0
assert bob.balance == 50.0

for bad_call in (
    lambda: BankAccount("X", -1),
    lambda: alice.deposit(0),
    lambda: alice.withdraw(-5),
    lambda: alice.withdraw(1_000),
):
    try:
        bad_call()
    except ValueError as exc:
        print("rejected:", exc)
    else:
        raise AssertionError("expected ValueError")
