"""Iterating yields code points; build output with join, not repeated +="""

text = "Hello \U0001F44B"          # waving hand

print("code points:", len(text))
print("last code point:", hex(ord(text[-1])))
print("ascii-safe:", ascii(text))

vowel_count = sum(1 for ch in "banana" if ch in "aeiou")
print("vowels:", vowel_count)

words = ["asyncio", "strings", "unicode"]
sentence = " ".join(words)
print("sentence:", sentence)

print("ord A:", ord("A"), "chr 97:", chr(97))
