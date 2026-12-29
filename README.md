<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-qdrant/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-qdrant?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-qdrant/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-qdrant/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Manage collections and search points with Qdrant clients, native filters and typed vector options.

Construct payload filters locally. Use a collection with the distance metric and vector dimensions expected by the embedding model.

## Installation

```sh
python -m pip install papilio-qdrant
```

## Quickstart

Filter before ranking. Product 2 has a higher score but is a draft. The local query prints 1 0.5.

```python
from papilio_qdrant import (
    Collection,
    Distance,
    Filter,
    Point,
    Qdrant,
    QueryResponse,
    VectorParams,
    match,
)


def find_active(products: Collection, vector: list[float]) -> QueryResponse:
    active = Filter(must=match("status", "active"))
    return products.query(query=vector, query_filter=active, limit=1)


with Qdrant.memory() as store:
    vectors = VectorParams(size=2, distance=Distance.DOT)
    store.native.create_collection("products", vectors_config=vectors)
    products = store.collection("products")
    products.upsert(
        [
            Point(id=1, vector=[0.5, 0.5], payload={"status": "active"}),
            Point(id=2, vector=[1.0, 0.0], payload={"status": "draft"}),
        ]
    )
    (product,) = find_active(products, [1.0, 0.0]).points
    print(product.id, product.score)
```

## Optional features

`dishka`

```sh
python -m pip install "papilio-qdrant[dishka]"
```

## Guides

- [Qdrant](https://github.com/PapilioAPI/papilio-qdrant/blob/main/docs/qdrant.md)

## Related packages

[`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-qdrant/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-qdrant/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-qdrant/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-qdrant/blob/main/SECURITY.md)
