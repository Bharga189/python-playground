"""End-to-end pricing: immutable line items, function strategies, an Order class."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


@dataclass(frozen=True, slots=True)
class LineItem:
    sku: str
    unit_price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise ValueError(f"{self.sku}: quantity must be positive")
        if self.unit_price < 0:
            raise ValueError(f"{self.sku}: price cannot be negative")

    @property
    def subtotal(self) -> Decimal:
        return (self.unit_price * self.quantity).quantize(CENT, ROUND_HALF_UP)


def percentage_discount(percent: Decimal):
    """Return a function that takes percent off an amount."""
    rate = Decimal(percent) / Decimal(100)

    def apply(amount: Decimal) -> Decimal:
        return (amount * (1 - rate)).quantize(CENT, ROUND_HALF_UP)

    return apply


def flat_discount(amount_off: Decimal):
    """Return a function that subtracts a fixed amount, never below zero."""

    def apply(amount: Decimal) -> Decimal:
        return max(Decimal("0"), amount - Decimal(amount_off)).quantize(CENT)

    return apply


def stack(*discounts):
    """Compose discount functions left to right."""

    def apply(amount: Decimal) -> Decimal:
        for discount in discounts:
            amount = discount(amount)
        return amount

    return apply


class Order:
    def __init__(self, order_id: str, items: list[LineItem], discount=None) -> None:
        if not items:
            raise ValueError("order needs at least one item")
        self.order_id = order_id
        self.items = list(items)
        self.discount = discount or (lambda amount: amount)

    @property
    def subtotal(self) -> Decimal:
        return sum((item.subtotal for item in self.items), Decimal("0.00"))

    @property
    def total(self) -> Decimal:
        return self.discount(self.subtotal).quantize(CENT)

    def receipt(self) -> list[str]:
        lines = [f"order {self.order_id}"]
        for item in self.items:
            lines.append(f"  {item.sku:<8} {item.quantity:>2} x {item.unit_price:>6} = {item.subtotal:>7}")
        lines.append(f"  subtotal {self.subtotal:>7}")
        lines.append(f"  total    {self.total:>7}")
        return lines


def parse_item(sku: str, price: str, quantity: str) -> LineItem:
    """Boundary parsing: convert text once, then keep Decimal values."""
    return LineItem(sku, Decimal(price), int(quantity))


items = [parse_item("coffee", "3.50", "2"), parse_item("mug", "8.00", "1")]
plain = Order("A-1", items)
print("\n".join(plain.receipt()))

discounted = Order("A-2", items, discount=stack(percentage_discount("10"), flat_discount("1.00")))
print("\n".join(discounted.receipt()))

try:
    parse_item("tea", "2.00", "0")
except ValueError as exc:
    print("rejected item:", exc)

try:
    Order("A-3", [])
except ValueError as exc:
    print("rejected order:", exc)
