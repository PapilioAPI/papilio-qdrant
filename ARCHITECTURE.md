# Papilio Qdrant architecture

Manage collections and search points with Qdrant clients, native filters and typed vector options.

## Usage boundary

Construct payload filters locally. Use a collection with the distance metric and vector dimensions expected by the embedding model.

## Package boundary

The repository builds `papilio_qdrant` from the directory of the same name at the repository root. Start at [the public API](papilio_qdrant/__init__.py).

The package groups its public code under `collections.py`, `dishka.py`, `payload.py`, `vectors.py`.

This package has no runtime dependency on another Papilio project.

## Import migration

This project owns the `qdrant` functionality extracted from `papilio-vector`. Import it through `papilio_qdrant`. [See usage](docs/README.md).
