# NumPy Learning Pack (Python)

**Topic:** NumPy (Numerical Python)  
**Language:** Python  
**Version:** 1.24.x / 2.0+ (examples compatible with both; NumPy 2.0 dispatch notes in PROS_CONS.md)

## Learning Order

1. **Basic** (`01-basic/`) - Setup, core array concepts, and fundamental operations
2. **Advanced** (`02-advanced/`) - Internals, performance, and sophisticated patterns
3. **Real-time Usage** (`03-real-time-usage/`) - Production scenarios, error handling, and observability

## Prerequisites

- Python 3.9+ installed
- NumPy installed: `pip install numpy`
- Basic familiarity with Python syntax

## Commands per Level

| Level | Command | Estimated Time |
|-------|---------|----------------|
| Basic | `python -c "import numpy; print(numpy.__version__)"` | 5 min |
| Advanced | `python -c "import numpy; a = numpy.array([1,2,3]); print(a.sum())"` | 10 min |
| Real-time | `python real_time_demo.py` | 15 min |

## Diagrams

- `diagrams/flow-array-lifecycle.mmd` - Array memory layout and operations
- `diagrams/flow-vectorized-operations.html` - Vectorized computation flow

## PROS & CONS

See [PROS_CONS.md](PROS_CONS.md) for detailed analysis.

---

*Generated with Codebuff 🤖*