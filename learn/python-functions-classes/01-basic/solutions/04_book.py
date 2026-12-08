"""Solution: composition between Author and Book."""

class Author:
    def __init__(self, name: str) -> None:
        self.name = name

    def __repr__(self) -> str:
        return f"Author(name={self.name!r})"


class Book:
    def __init__(self, title: str, author: Author, pages: int) -> None:
        if pages <= 0:
            raise ValueError("pages must be positive")
        self.title = title
        self.author = author
        self.pages = pages

    def summary(self) -> str:
        return f"{self.title} by {self.author.name} ({self.pages} pages)"

    def __repr__(self) -> str:
        return f"Book(title={self.title!r}, author={self.author.name!r}, pages={self.pages})"


ada = Author("Ada Lovelace")
book = Book("Notes", ada, 120)
print(book)
print(book.summary())
assert book.summary() == "Notes by Ada Lovelace (120 pages)"

replacement = Author("Ada Lovelace")
book.author = replacement
assert book.summary() == "Notes by Ada Lovelace (120 pages)"

book.author.name = "A. Lovelace"
print("after rename:", book.summary())
assert "A. Lovelace" in book.summary()
