"""A method is a function stored on a class; it receives the instance."""

def area(width: float, height: float) -> float:
    return width * height


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def scaled(self, factor: float) -> "Rectangle":
        return Rectangle(self.width * factor, self.height * factor)


box = Rectangle(2.0, 3.0)

print("function call:", area(2.0, 3.0))
print("method call:", box.area())

# The class attribute is still a plain function.
print("class attribute type:", type(Rectangle.area).__name__)
print("explicit self:", Rectangle.area(box))

# Accessing it through an instance creates a bound method.
bound = box.area
print("bound type:", type(bound).__name__)
print("bound call:", bound())
print("is the class attribute a descriptor:", hasattr(Rectangle.area, "__get__"))

# A method can build and return another instance.
bigger = box.scaled(2.0)
print("scaled area:", bigger.area(), "original:", box.area())

# Functions and methods are both callable, but only methods carry self.
print("function argc:", area.__code__.co_argcount)
print("method argc includes self:", Rectangle.area.__code__.co_argcount)
print("method name:", box.area.__name__)
