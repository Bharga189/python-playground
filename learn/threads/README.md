# Python Threads Learning Pack

## Overview

This learning pack covers threading and concurrency in Python, from basic concepts to real-world production usage. The material is structured into three levels:

- **Basic**: Core threading concepts, synchronization primitives, and simple patterns
- **Advanced**: Internals, performance, edge cases, and advanced patterns
- **Real-time Usage**: Production scenarios, error handling, observability, and deployment

## Learning Order

1. Start with `01-basic/` - fundamental concepts and working examples
2. Progress to `02-advanced/` - internals and performance optimization
3. Apply to real-world scenarios in `03-real-time-usage/`

## Prerequisites

- Python 3.8+ recommended
- Familiarity with basic Python syntax and functions
- Understanding of the Global Interpreter Lock (GIL) basics

## Commands

```bash
# Install any needed packages
pip install --upgrade pip

# Run a basic example
python learn/threads/01-basic/examples/01_understanding_threads.py

# Run exercises
python learn/threads/01-basic/exercises/01_basic_concepts.py

# Check diagrams
open diagrams/thread_lifecycle.html
```

## Estimated Time

- **Basic**: 2-3 hours
- **Advanced**: 3-4 hours
- **Real-time Usage**: 4-5 hours

## Diagrams

Diagrams are located in the `diagrams/` directory and include:
- Thread lifecycle flow
- Producer-consumer pattern
- GIL interaction diagram

See each level's README for diagram links.