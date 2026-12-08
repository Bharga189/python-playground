def is_palindrome(text: str) -> bool:
    normalized = "".join(ch.casefold() for ch in text if ch.isalnum())
    return normalized == normalized[::-1]


assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("racecar") is True
assert is_palindrome("hello") is False

for text in ["A man, a plan, a canal: Panama", "racecar", "hello"]:
    print(repr(text), "->", is_palindrome(text))
