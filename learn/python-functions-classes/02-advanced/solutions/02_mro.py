"""Solution: cooperative multiple inheritance and the MRO."""

class A:
    def __init__(self, **kwargs) -> None:
        self.order.append("A")
        super().__init__(**kwargs)


class B(A):
    def __init__(self, **kwargs) -> None:
        self.order.append("B")
        super().__init__(**kwargs)


class C(A):
    def __init__(self, **kwargs) -> None:
        self.order.append("C")
        super().__init__(**kwargs)


class D(B, C):
    def __init__(self) -> None:
        self.order: list[str] = []
        super().__init__()


instance = D()
print("MRO:", [cls.__name__ for cls in D.__mro__])
print("order:", instance.order)

# A runs once because both B and C forward to the same super() chain,
# and object.__init__ consumes the final empty kwargs.
assert instance.order == ["B", "C", "A"]
print("assertions passed")
