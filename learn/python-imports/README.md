# Python Import Topics Learning Pack

## Overview

This learning pack covers Python's import system and standard library modules, from basic import patterns to advanced package management. The material is structured into three levels:

- **Basic**: Core import patterns, standard library modules, and file system operations
- **Advanced**: Performance, packaging, and advanced import techniques
- **Real-time Usage**: Production scenarios, package management, and deployment

## Learning Order

1. Start with `01-basic/` - fundamental import patterns and core modules
2. Progress to `02-advanced/` - performance, packaging, and edge cases
3. Apply to real-world scenarios in `03-real-time-usage/`

## Prerequisites

- Python 3.8+ recommended
- Familiarity with Python syntax and basic programming concepts
- Understanding of virtual environments

## Included Topics

The pack covers these import topic categories:

| Category | Modules | Focus |
|----------|---------|-------|
| OS/Path | `os`, `os.path`, `pathlib` | File system operations, paths |
| System | `sys`, `platform` | System parameters, platform checks |
| Args/Opts | `argparse`, `sys.argv` | Command-line argument parsing |
| Time/Date | `time`, `datetime`, `calendar` | Timing, date/time manipulation |
| Random | `random`, `secrets` | Random number generation, security |
| Collections | `collections`, `defaultdict`, `Counter` | Special container datatypes |
| Itertools | `itertools` | Efficient looping utilities |
| JSON | `json` | JSON encoding/decoding |
| Hashlib | `hashlib` | Cryptographic hashes |
| URLlib | `urllib.request`, `urllib.parse` | HTTP requests, URL parsing |
| HTTPClient | `http.client` | Low-level HTTP |
| Logging | `logging` | Flexible error/logging framework |
| Template | `string.Template` | String substitution |
| UnitTest | `unittest` | Built-in testing framework |
| VirtualEnv | `venv` | Virtual environment creation |

## Commands

```bash
# Install any needed packages (rare - most are stdlib)
pip install --upgrade pip

# Run a basic example
python learn/python-imports/01-basic/examples/01_os_path_usage.py

# Run exercises
python learn/python-imports/01-basic/exercises/01_basic_imports.py

# Check diagrams
open diagrams/import_lifecycle.html
```

## Estimated Time

- **Basic**: 3-4 hours
- **Advanced**: 4-5 hours
- **Real-time Usage**: 5-6 hours

## Diagrams

Diagrams are located in the `diagrams/` directory and include:
- Import lifecycle flow
- Module dependency diagram
- Virtual environment setup flow

See each level's README for diagram links.