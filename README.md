<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Manage collections and search points with Qdrant clients, native filters and typed vector options.

Construct payload filters locally. Use a collection with the distance metric and vector dimensions expected by the embedding model.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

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

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-qdrant/issues)
