# Basic exercises

Write each answer in a new file and run it. Do not open `../solutions/` until your version runs.

## 1. Signature practice

Write `describe(name, role="user", *, active=True)` that returns `"Ada (user, active)"` or `"Ada (user, inactive)"` depending on the keyword-only flag. Call it once with only a name, once with a role, and once with `active=False`. Assert all three strings.

**You should learn:** defaults apply per call; keyword-only parameters must be passed by name.

## 2. Fix the shared bucket

This function leaks state between calls:

```python
def collect(value, bucket=[]):
    bucket.append(value)
    return bucket
```

Rewrite it so each call without a bucket gets a fresh list, while a caller-supplied bucket is still mutated and returned. Prove that two default calls do not share storage and that the caller's list is reused when passed.

**You should learn:** never use a mutable object as a default; `None` is the sentinel.

## 3. Small class with invariants

Write `BankAccount(owner, balance=0.0)` with `deposit(amount)` and `withdraw(amount)`. Reject negative opening balances, non-positive amounts, and withdrawals larger than the balance with `ValueError`. Add `__repr__`. Create two accounts, move money in one, and assert the other is unchanged.

**You should learn:** `__init__` establishes invariants; methods preserve them.

## 4. Compose two classes

Write `Author(name)` and `Book(title, author, pages)`. `Book.summary()` must delegate to the author object and return `"<title> by <author> (<pages> pages)"`. Swap in a different `Author` instance with the same name and assert the summary changes only if the name changes.

**You should learn:** an object can hold another object and call its methods; this is composition.

## Check yourself

- [ ] Exercise 1 produces all three expected strings.
- [ ] Exercise 2 never shares the default list.
- [ ] Exercise 3 rejects each invalid case.
- [ ] Exercise 4 builds its text from the author object, not a copied name.
