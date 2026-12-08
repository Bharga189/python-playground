"""Python 3.11+ -- find implicit text I/O before the 3.15 default changes it.

Scenario: CI gates a service with `-X warn_default_encoding` and treats
`EncodingWarning` as an error. A file opened without an explicit codec fails
the gate; the same file with `encoding="utf-8"` passes. This is the audit
path the Python 3.15 notes recommend for the PEP 686 migration.

Requires: Python 3.11+ (PEP 597)
Run: python examples/03_audit_implicit_io.py
"""

import subprocess
import sys
import tempfile

IMPLICIT = "open(sys.argv[1], 'w').write('x')"
EXPLICIT = "open(sys.argv[1], 'w', encoding='utf-8').write('x')"


def audit(code: str, path: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-X",
            "warn_default_encoding",
            "-W",
            "error::EncodingWarning",
            "-c",
            import_sys(code),
            path,
        ],
        capture_output=True,
        text=True,
    )


def import_sys(code: str) -> str:
    return "import sys; " + code


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        implicit = audit(IMPLICIT, f"{tmp}/implicit.txt")
        explicit = audit(EXPLICIT, f"{tmp}/explicit.txt")

    print(f"implicit encoding: exit={implicit.returncode} "
          f"EncodingWarning={'EncodingWarning' in implicit.stderr}")
    print(f"explicit encoding: exit={explicit.returncode}")

    assert implicit.returncode != 0
    assert "EncodingWarning" in implicit.stderr
    assert explicit.returncode == 0, explicit.stderr
    print("PASS: the audit gate fails implicit text I/O and passes explicit codecs")


if __name__ == "__main__":
    main()
