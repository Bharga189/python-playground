# Python Imports: Pros & Cons

## The Topic Itself

| Advantage | Why It Matters | Cost / Caveat |
|-----------|----------------|---------------|
| Batteries included | Standard library covers most needs, no external deps for common tasks | Some domains need specialized third-party packages |
| Consistent API | All stdlib modules follow Python conventions | Large number of modules can be overwhelming |
| Zero installation | No `pip install` needed for stdlib | Third-party packages require network and maintenance |
| Battle-tested | Stdlib modules used by millions of projects | Older modules may have legacy design decisions |

## Options Within the Topic

| Approach | Criteria | When to Use | When Not to Use |
|----------|----------|-------------|-----------------|
| `import module` | Simplicity, readability | Most situations, default choice | When you need specific subsets |
| `from module import function` | Concise, direct usage | Small scripts, specific function needed | Can pollute namespace, harder to track origins |
| `import module as md` | Avoid namespace conflicts | When module names conflict | Slightly more verbose |
| `from module import *` | Quick prototyping | Interactive use, REPL | Strongly discouraged in production |
| `importlib.import_programmatic` | Dynamic loading | Plugins, dynamic discovery | Overkill for static code, harder to read |

## When to Use / When Not to Use

**Use standard `import module` when:**
- You need the full module functionality
- Readability and explicit origins matter
- No namespace concerns

**Avoid `from module import *` when:**
- In production code or modules
- You care about namespace pollution
- You need to track where names come from

**Use `from module import function` when:**
- You only need one or two specific functions
- Script simplicity is prioritized
- You're certain there are no name conflicts

**Consider `importlib` for:**
- Plugin architectures
- Dynamic module discovery
- When module names come from configuration or user input

## Costs

| Cost | Description |
|------|-------------|
| Learning Curve | Remembering which modules exist and their APIs |
| Ecosystem Maturity | Stdlib is stable, but third-party packages evolve faster |
| Performance Overhead | Some modules (e.g., `logging`) have some overhead, but generally negligible |
| Operational Burden | Managing third-party package versions and compatibility |
| Lock-in | Stdlib is stable across Python versions; third-party may break between versions |