<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Manage collections and search points with Qdrant clients, native filters and typed vector options.

Construct payload filters locally. Use a collection with the distance metric and vector dimensions expected by the embedding model.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_qdrant import match

condition = match("group", "docs")
assert condition.key == "group"
```

## Optional features

`dishka`

Example installation

```sh
python -m pip install ".[dishka]"
```

## Related packages

[`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-qdrant/issues)
