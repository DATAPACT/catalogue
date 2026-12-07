<div class="tool-header">
  <h1>Lion-Linker</h1>
  <img src="./images/SINTEF_Logo_Sentrert_RGB.svg" alt="SINTEF logo" width="220">
</div>

## **General Description**
Lion-Linker is a Python library that uses large language models (LLMs) to perform entity linking and disambiguation for tabular data. It takes tabular inputs, retrieves candidate entities, and ranks them to produce linked entities that can be used for dataset enrichment and downstream analysis within DATAPACT workflows.

## **Related Compliance aspects**

- Data/AI pipeline step implementation for data enrichment

## **Main Goal/Functionalities**
- LLM-assisted entity linking and ambiguity resolution for tabular data
- Candidate ranking with top-k suggestions for ambiguous cells
- Outputs suitable for dataset enrichment and analysis workflows

## **Architecture**

![Lion-Linker Architecture](./images/lion-linker-architecture-placeholder.svg)

## **Component Definition**
Lion-Linker is a modular library that accepts tabular inputs, integrates with external candidate retrieval services or knowledge bases, and applies LLM-based ranking to select the most relevant entity for each target cell. The resulting links can be exported as enriched tables or structured outputs for further processing.

## **Screenshots**

n/a

## **Commercial Information**

| Organisation (s) | License Nature | License |
|------------------|----------------|---------|
| SINTEF | Open Source | Apache License 2.0 |

## **Expected KPIs**

| What (types) | How (Process) | Values |
|--------------|----------------|--------|
| **Multi-Retriever Support** | Integration validation through end-to-end execution using different candidate retrieval services without modifying the ranking logic. Validation includes successful linking runs using each retriever backend. | Support for at least 3 retrieval backends: LamAPI, Wikidata Lookup API, and Wikidata SPARQL endpoint |
| **Multi-Ontology & Entity Type Support** | Demonstrated entity linking experiments using different ontology or semantic schemas. Validation includes configurable ontology selection and output aligned with ontology identifiers (e.g., URI, QID). | Support for at least 3 semantic targets such as: **schema.org** (general semantic vocabulary), **DPV / DPV-AI** (privacy and AI domain ontology), and **NER-derived type schema** with both coarse categories (e.g., Person, Organization, Location) and fine-grained entity types |
| **Explainability & Confidence Output** | Structured output validation ensuring that each linking decision includes explanation metadata and a numeric confidence score. | 100% of predictions include: selected entity, ranked candidate list (top-k), explanation of the selection, and confidence score |

## **Related Project Links**
| Project Links |
| ------------- |
| Related GitHub repository (Lion-Linker) <https://github.com/enRichMyData/lion_linker> |

## **How To Install**
Lion-Linker is a Python library (Python 3.10 or newer) with an optional REST API service. It needs an LLM (a local Ollama server, OpenRouter or Cerebras Cloud) and a candidate retrieval service compatible with LamAPI.

### Detailed steps

1. Install the version used in DataPACT, 0.1.0:
   ```bash
   pip install lion-linker==0.1.0
   ```
2. For a local model, install [Ollama](https://ollama.com/download) and start it:
   ```bash
   ollama serve
   ```
3. Create a `.env` file from `.env.template` and set the retrieval service:
   ```bash
   RETRIEVER_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
   RETRIEVER_TOKEN=<your token>
   # only for OpenRouter or Cerebras Cloud
   OPENAI_API_KEY=<key>
   CEREBRAS_API_KEY=<key>
   ```
4. Optional, REST API service with MongoDB:
   ```bash
   git clone https://github.com/enRichMyData/lion_linker.git
   cd lion_linker
   git checkout v0.1.0
   cd docker/service
   docker compose up --build
   ```
   The API listens on `http://localhost:9000`. It has no authentication of its own: keep it on a private network.

## **How To Use**

From the command line or from Python, see the [README of v0.1.0](https://github.com/enRichMyData/lion_linker/blob/v0.1.0/README.md#usage).

Through the REST API, send one or more tables to `POST /annotate`, then poll the job:

```bash
curl -s -X POST "http://localhost:9000/annotate" -H "Content-Type: application/json" \
  -d '[{"datasetName": "demo", "tableName": "films", "header": ["Title", "Place"],
        "rows": [{"idRow": 1, "data": ["The Matrix", "USA"]}],
        "lionConfig": {"mentionColumns": ["Title"], "modelName": "gemma2:2b"},
        "retrieverConfig": {"numCandidates": 5}}]'
curl -s "http://localhost:9000/annotate/<job_id>"
```

`GET /dataset/{dataset_id}/table/{table_id}` returns the latest job of a table with its predictions, page by page.

## **Other Information**

Version in DataPACT: 0.1.0 ([release](https://github.com/enRichMyData/lion_linker/releases/tag/v0.1.0), PyPI [`lion-linker` 0.1.0](https://pypi.org/project/lion-linker/0.1.0/)). Lion-Linker has not been developed further in DataPACT; see the [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md). [Moose](https://github.com/DATAPACT/moose) extends its approach to ontology-aware annotation. Contact: Roberto Avogadro, SINTEF.

## **OpenAPI Specification**

Served by the REST API at `http://localhost:9000/openapi.json` (Swagger UI at `/docs`); reference: <https://github.com/enRichMyData/lion_linker/blob/v0.1.0/docs/api_reference.md>

## **Additional Links**

- [User documentation](./User%20documentation.md)
- [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md)
- [2nd Year Release Summary](./2nd%20Year%20Release%20Summary.md)
