# Papilio Qdrant guide

Manage collections and search points with Qdrant clients, native filters and typed vector options.

```python
from papilio_qdrant import match

condition = match("group", "docs")
assert condition.key == "group"
```

## Guides

- [Qdrant](qdrant.md)

## Optional dependencies

- `dishka` — `dishka>=1.10,<2`
