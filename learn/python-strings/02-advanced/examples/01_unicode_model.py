"""The same glyph can be one code point or several; len() counts code points."""

import unicodedata

composed = "\u00e9"            # é as one code point
decomposed = "e\u0301"         # e + combining acute accent

print("composed length:", len(composed))
print("decomposed length:", len(decomposed))
print("equal:", composed == decomposed)
print("decomposed code points:", [hex(ord(ch)) for ch in decomposed])
print("decomposed ascii:", ascii(decomposed))

nfc = unicodedata.normalize("NFC", decomposed)
print("nfc equal:", nfc == composed, "nfc length:", len(nfc))

family = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"
print("family code points:", len(family))
print("family utf-8 bytes:", len(family.encode("utf-8")))
print("family ascii:", ascii(family))
print("first code point name:", unicodedata.name(family[0]))

sharp_s = "\u00df"             # ß
print("sharp s upper:", sharp_s.upper(), "length:", len(sharp_s.upper()))
print("sharp s casefold:", sharp_s.casefold())
