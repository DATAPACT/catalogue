### Lion-Linker 0.1.0

- Release date: 2026-12-04
- Repository: https://github.com/enRichMyData/lion_linker (DataPACT catalogue entry: https://github.com/DATAPACT/lion_linker)
- Release/tag: https://github.com/enRichMyData/lion_linker/releases/tag/v0.1.0
- Version: 0.1.0, the same code as the PyPI package [`lion-linker` 0.1.0](https://pypi.org/project/lion-linker/0.1.0/) (published 2026-01-09)
- Release owner/contact: Roberto Avogadro, SINTEF ([issues](https://github.com/enRichMyData/lion_linker/issues))
- Previous version: N/A (first tagged release; the same code as integrated in DataPACT)
- Status: stable, maintained (no new development in DataPACT)

### Summary

Lion-Linker is a Python library that uses large language models (LLMs) to link the values in table cells to entities of a knowledge graph. It retrieves candidate entities for each cell, asks an LLM to rank them, and returns the chosen entity with the ranked candidates and an explanation.

Lion-Linker was brought into DataPACT as an existing tool. It has not been developed further in the project's second year, and this release has no functional change. The Year-2 release tags the version published on PyPI, `lion-linker` 0.1.0, as the version available to DataPACT pipelines, and brings the documentation and installation instructions up to date. Moose, a new DataPACT tool, builds on the same approach for ontology-aware annotation.

The release is for DataPACT partners and developers who need LLM-assisted entity linking and disambiguation of tabular data.

### Tool update

- No new features, fixes or removed features in the Year-2 period.
- The version available in DataPACT is 0.1.0, published on PyPI on 2026-01-09 and tagged [`v0.1.0`](https://github.com/enRichMyData/lion_linker/releases/tag/v0.1.0) at commit `42fce46` (2025-12-16). Its last changes before integration (October–November 2025) were:
  - Cerebras Cloud as an LLM provider, next to Ollama and OpenRouter.
  - Explanations and a candidate ranking in the LLM answer; larger default chunk size (16 rows).
  - REST API (FastAPI, MongoDB job store) with CORS, and Docker Compose for the API and the CLI.
- Later commits on the upstream `main` branch (a new job API with API keys, multipart upload, January–February 2026) are not part of this release.
- Documentation: the catalogue page ([docs/README.md](./README.md)) now contains the installation and usage steps instead of only a link.

### Requirements and compatibility

- Supported platforms/runtimes: Python 3.10 or newer; Linux and macOS. Docker and Docker Compose for the REST API service.
- Dependencies/integrations:
  - An LLM: a local [Ollama](https://ollama.com/) server, or OpenRouter or Cerebras Cloud.
  - A candidate retrieval service compatible with LamAPI (`RETRIEVER_ENDPOINT`, `RETRIEVER_TOKEN`).
  - MongoDB for the REST API (job store).
  - Optional: the `tablellama` extra for TableLlama, the `app` extra for the FastAPI service.
- Compatibility with previous versions: unchanged; no compatibility change.
- Known limitations: no new development is planned in DataPACT; the quality of the linking depends on the LLM chosen. The PyPI metadata of 0.1.0 declares the MIT licence; the repository is licensed under Apache-2.0.

### Upgrade and migration

No migration is needed: the code is the same as the version integrated in DataPACT.

### Installation and deployment

**Python library**

```bash
pip install lion-linker==0.1.0
```

Install and start Ollama if you use a local model ([download](https://ollama.com/download)):

```bash
ollama serve
```

Create a `.env` file from `.env.template` and set the retrieval service:

```bash
RETRIEVER_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
RETRIEVER_TOKEN=<your token>
# only for OpenRouter or Cerebras Cloud
OPENAI_API_KEY=<key>
CEREBRAS_API_KEY=<key>
```

**REST API service (Docker Compose)**

```bash
git clone https://github.com/enRichMyData/lion_linker.git
cd lion_linker
git checkout v0.1.0
cd docker/service
docker compose up --build
```

The API is then available at `http://localhost:9000`, with Swagger UI at `http://localhost:9000/docs`. Send tables to `POST /annotate` and poll `GET /annotate/{job_id}`.

The Python, CLI and REST examples are in the [README of v0.1.0](https://github.com/enRichMyData/lion_linker/blob/v0.1.0/README.md).

### Security, privacy, and data handling

- Cell values and their context are sent to the configured candidate retrieval service and to the LLM provider. For confidential tables, use a local Ollama model and a self-hosted retrieval service.
- The REST API keeps datasets, tables, jobs and predictions in MongoDB and intermediate files in `WORKSPACE_PATH`. The operator is responsible for access control, retention and deletion.
- The REST API of 0.1.0 has no authentication of its own (an optional `token` per job is checked when polling). Do not expose it publicly; put it behind an authenticating proxy or on a private network.

### Documentation

- Tool description: https://github.com/DATAPACT/lion_linker/blob/main/docs/README.md
- User guide: https://github.com/DATAPACT/lion_linker/blob/main/docs/User%20documentation.md
- API/technical reference: https://github.com/enRichMyData/lion_linker/blob/v0.1.0/docs/api_reference.md

### Demo and media

- Demo video: N/A

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
