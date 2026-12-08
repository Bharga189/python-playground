"""Python 3.15+ -- switching UTF-8 mode off, and what child processes inherit.

Scenario: a service pins the old encoding for one legacy file reader with
`-X utf8=0`, then launches a worker with subprocess. The flag does not reach
the child; only `PYTHONUTF8=0` in the environment does. `encoding="locale"`
is the in-process escape hatch and keeps working either way.

Requires: Python 3.15+ (run it on 3.15.2)
Run: python examples/02_opt_out_inheritance.py
"""

import json
import locale
import os
import subprocess
import sys
import tempfile

CHILD = (
    "import json, sys; "
    "print(json.dumps({'mode': sys.flags.utf8_mode, "
    "'stdout': sys.stdout.encoding}))"
)

PARENT = (
    "import json, subprocess, sys; "
    f"child = subprocess.run([sys.executable, '-c', {CHILD!r}], "
    "capture_output=True, text=True); "
    "print(json.dumps({'parent_mode': sys.flags.utf8_mode, "
    "'parent_stdout': sys.stdout.encoding, 'child': json.loads(child.stdout)}))"
)


def run(extra_args: list[str], env: dict[str, str]) -> dict:
    result = subprocess.run(
        [sys.executable, *extra_args, "-c", PARENT],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def main() -> None:
    if sys.version_info < (3, 15):
        raise SystemExit("This example demonstrates Python 3.15 behavior; run it on 3.15+")

    base_env = os.environ.copy()
    base_env.pop("PYTHONUTF8", None)

    default = run([], base_env)
    flag_only = run(["-X", "utf8=0"], base_env)

    env_off = base_env.copy()
    env_off["PYTHONUTF8"] = "0"
    env_only = run([], env_off)

    print(f"default:        parent_mode={default['parent_mode']} "
          f"child_mode={default['child']['mode']} "
          f"stdout={default['parent_stdout']}")
    print(f"-X utf8=0:      parent_mode={flag_only['parent_mode']} "
          f"child_mode={flag_only['child']['mode']} "
          f"stdout={flag_only['parent_stdout']}")
    print(f"PYTHONUTF8=0:   parent_mode={env_only['parent_mode']} "
          f"child_mode={env_only['child']['mode']} "
          f"stdout={env_only['parent_stdout']}")

    assert default["parent_mode"] == 1 and default["child"]["mode"] == 1
    assert flag_only["parent_mode"] == 0
    assert flag_only["child"]["mode"] == 1, "the -X flag unexpectedly reached the child"
    assert env_only["parent_mode"] == 0 and env_only["child"]["mode"] == 0

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "legacy.txt")
        with open(path, "w", encoding="locale") as handle:
            handle.write("caf\u00e9")
        with open(path, "rb") as handle:
            legacy_bytes = handle.read()

    print(f"encoding='locale' bytes: {legacy_bytes!a} (locale={locale.getencoding()})")
    assert legacy_bytes == "caf\u00e9".encode(locale.getencoding())
    print("PASS: -X utf8=0 is process-local; PYTHONUTF8=0 reaches children")


if __name__ == "__main__":
    main()
