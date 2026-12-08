# Basic Level: Python Import Fundamentals

## What You'll Learn

- How to import modules using different syntaxes
- Standard library modules for common tasks
- File system operations with `os` and `pathlib`
- Command-line argument parsing with `argparse`
- Basic timing and date operations

## Setup

Most modules are part of Python's standard library — no `pip install` needed.

## Core Vocabulary

- **Import**: Bringing module names into your namespace
- **Standard Library**: Modules included with Python (no installation required)
- **Third-Party**: Packages installed via `pip`
- **Namespace**: The mapping of names to objects in your script

## Examples (7 numbered examples, each teaching one concept)

1. `01_standard_import.py` — Basic `import module` syntax
2. `02_from_import.py` — `from module import function` syntax
3. `03_os_path_usage.py` — File system operations with `os` and `pathlib`
4. `04_argparse_basic.py` — Command-line argument parsing
5. `05_datetime_basic.py` — Date and time operations
6. `06_random_basic.py` — Random number generation and secrets
7. `07_json_basic.py` — JSON encoding and decoding

Each example is a standalone Python file runnable with `python <filename>.py`.

## Exercises (3–5 exercises with solutions)

1. Import the `os` module and print the current working directory
2. Use `argparse` to create a script that accepts a `--name` greeting parameter
3. Use `datetime` to calculate the date 7 days from now

## Solutions

See `solutions/` directory for full solutions with explanations.

## Self-Check Checklist

- [ ] I can use `import module` syntax correctly
- [ ] I can use `from module import function` syntax correctly
- [ ] I can import and use `os.path` for file path operations
- [ ] I can use `argparse` to parse command-line arguments
- [ ] I can use `datetime` for basic date/time operations
- [ ] I can use `json` to read/write JSON data
- [ ] I understand the difference between stdlib and third-party imports