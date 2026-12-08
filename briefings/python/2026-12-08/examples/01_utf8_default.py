"""Python 3.15.2 -- PEP 686 makes UTF-8 the default text encoding.

Scenario: a batch job writes and reads a small text file without passing an
`encoding`, then reports the encoding used for stdout. The same script is
meant to show the platform default on 3.11-3.14 versus 3.15+.

Requires: Python 3.11+ (behavior differs by version by design)
Run: python examples/01_utf8_default.py
"""

import codecs
import locale
import os
import sys
import tempfile

TEXT = "caf\u00e9"  # cafe with an acute accent
UTF8_BYTES = TEXT.encode("utf-8")
LOCALE_BYTES = TEXT.encode(locale.getencoding())


def normalized(encoding: str) -> str:
    return codecs.lookup(encoding).name


def main() -> None:
    expected_default = "utf-8" if sys.flags.utf8_mode else locale.getencoding()

    print(f"version:            {sys.version.split()[0]}")
    print(f"utf8_mode:          {sys.flags.utf8_mode}")
    print(f"stdout encoding:    {sys.stdout.encoding}")
    print(f"preferred encoding: {locale.getpreferredencoding(False)}")
    print(f"locale encoding:    {locale.getencoding()}")

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "probe.txt")

        with open(path, "w") as handle:  # deliberately no encoding
            handle.write(TEXT)
        with open(path, "rb") as handle:
            implicit_bytes = handle.read()

        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
        with open(path, "rb") as handle:
            explicit_utf8_bytes = handle.read()

        with open(path, "w", encoding="locale") as handle:
            handle.write(TEXT)
        with open(path, "rb") as handle:
            explicit_locale_bytes = handle.read()

    print(f"implicit file:      {implicit_bytes!a}")
    print(f"explicit utf-8:     {explicit_utf8_bytes!a}")
    print(f"encoding='locale':  {explicit_locale_bytes!a}")

    assert implicit_bytes == TEXT.encode(expected_default), (
        f"default file encoding did not match {expected_default!r}"
    )
    assert explicit_utf8_bytes == UTF8_BYTES
    assert explicit_locale_bytes == LOCALE_BYTES
    assert normalized(sys.stdout.encoding) == normalized(expected_default), (
        sys.stdout.encoding,
        expected_default,
    )

    if sys.flags.utf8_mode:
        assert implicit_bytes != explicit_locale_bytes or LOCALE_BYTES == UTF8_BYTES
        print("PASS: file and stdout defaulted to UTF-8 (PEP 686)")
    else:
        print(f"PASS: file and stdout defaulted to the locale ({locale.getencoding()})")


if __name__ == "__main__":
    main()
