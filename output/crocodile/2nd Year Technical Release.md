### Crocodile 0.1.1

- Release date: 2026-12-04
- Repository: https://github.com/enRichMyData/crocodile (DataPACT catalogue entry: https://github.com/DATAPACT/crocodile)
- Release/tag: https://github.com/enRichMyData/crocodile/releases/tag/v0.1.1
- Version: 0.1.1, the same code as the PyPI package [`crocodile-linker` 0.1.1](https://pypi.org/project/crocodile-linker/0.1.1/) (published 2026-01-09)
- Release owner/contact: Roberto Avogadro, SINTEF ([issues](https://github.com/enRichMyData/crocodile/issues))
- Previous version: the same code, as integrated in DataPACT (catalogue created 2026-02-05)
- Status: stable, maintained (no new development in DataPACT)

### Summary

Crocodile is a Python library for entity linking over tabular data: it links the values in table cells to entities of a knowledge graph, such as Wikidata, so that a dataset can be enriched and annotated.

Crocodile was brought into DataPACT as an existing tool. It has not been developed further in the project's second year, and this release has no functional change. The Year-2 release tags the version published on PyPI, `crocodile-linker` 0.1.1, as the version available to DataPACT pipelines, and brings the documentation and the installation instructions up to date.

The release is for DataPACT partners and developers who need to enrich tabular data with entity identifiers inside a data or AI pipeline.

### Tool update

- No new features, fixes or removed features in the Year-2 period.
- The version available in DataPACT is 0.1.1, published on PyPI on 2026-01-09 and tagged [`v0.1.1`](https://github.com/enRichMyData/crocodile/releases/tag/v0.1.1) in the repository. Compared with 0.1.0 (2025-12-16, the first PyPI release as `crocodile-linker`), it loads the default ranking model from the installed package, so the model is found after a `pip install`.
- Later commits on the upstream `main` branch (job API request ids, automatic match threshold, January–February 2026) are not part of this release.
- Documentation: the catalogue page ([docs/README.md](./README.md)) now contains the installation and usage steps instead of only a link.

### Requirements and compatibility

- Supported platforms/runtimes: Python 3.9 or newer; Linux and macOS.
- Dependencies/integrations:
  - MongoDB (job store and cache), reachable from the library or the containers.
  - An entity retrieval service compatible with LamAPI (for example `https://lamapi.hel.sintef.cloud/lookup/entity-retrieval`).
  - The spaCy model `en_core_web_sm`.
  - Optional: Docker and Docker Compose for the provided compose files; the `app` extra for the FastAPI service.
- Compatibility with previous versions: unchanged; no compatibility change.
- Known limitations: no new development is planned in DataPACT. The PyPI metadata of 0.1.1 declares the MIT licence; the repository is licensed under Apache-2.0.

### Upgrade and migration

No migration is needed: the code is the same as the version integrated in DataPACT.

### Installation and deployment

Install from PyPI:

```bash
pip install crocodile-linker==0.1.1
# optional FastAPI app dependencies
pip install 'crocodile-linker[app]==0.1.1'
python -m spacy download en_core_web_sm
```

Or install the same version from source:

```bash
git clone https://github.com/enRichMyData/crocodile.git
cd crocodile
git checkout v0.1.1
pip install -e .
python -m spacy download en_core_web_sm
```

Configure the entity retrieval service in a `.env` file:

```ini
ENTITY_RETRIEVAL_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
ENTITY_RETRIEVAL_TOKEN=<your token>
```

Run it from the command line, with a MongoDB instance on `localhost:27017`:

```bash
python3 -m crocodile.cli \
  --croco.input_csv tables/imdb_top_1000.csv \
  --croco.entity_retrieval_endpoint "$ENTITY_RETRIEVAL_ENDPOINT" \
  --croco.entity_retrieval_token "$ENTITY_RETRIEVAL_TOKEN" \
  --croco.mongo_uri "localhost:27017"
```

The Python API and the column-type options are described in the [upstream README](https://github.com/enRichMyData/crocodile#usage).

### Security, privacy, and data handling

- Cell values are sent to the configured entity retrieval service. Use a service you trust, or a self-hosted one, for confidential tables.
- Tables, candidates and results are stored in the configured MongoDB database. The operator is responsible for access control, retention and deletion in that database.
- Keep the retrieval token in `.env` or another secret store; do not commit it.

### Documentation

- Tool description: https://github.com/DATAPACT/crocodile/blob/main/docs/README.md
- User guide: https://github.com/DATAPACT/crocodile/blob/main/docs/User%20documentation.md
- API/technical reference: N/A (Python API and CLI documented in the [upstream README](https://github.com/enRichMyData/crocodile#usage))

### Demo and media

- Demo video: N/A

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
