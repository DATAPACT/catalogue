# DAVE: Document Assistant for Validation and Exploration

Powered by

<img src="https://www.unimib.it/sites/default/files/styles/foto_paragrafo_testo_640x360/public/logoist_3.jpg?itok=BigfOgRf" alt="UniMiB logo" width="80" />



## **General Description**

DAVE is an AI-powered framework designed for assisted analysis of document collections in knowledge-intensive domains. It enables domain experts to efficiently explore and analyze large text corpora through a combination of:

- **Entity-driven faceted search** for structured information retrieval
- **Conversational AI interface** for natural language questions, answered from the documents with sentence-level citations
- **Interactive entity annotation and correction** for improved knowledge management
- **Pseudonymization of personal data**, with role-controlled access to the real names

DAVE is particularly useful in domains such as **law, healthcare, finance, and real estate**, where factual data is closely tied to entities and their relationships.

Current version: **DAVE 2.0.0** (end-of-year 2 release). See [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md) for what changed.


## **Related Compliance aspects**
- Traceability and Transparency of AI-Generated Outputs: every chat answer cites the document passages it is based on, and the full prompt sent to the model can be inspected
- Operational Human Oversight: users review and correct annotations and entity clusters; administrators decide which roles may use each feature
- PII Protection and Pseudonymization: documents are pseudonymized at upload; seeing real names is a separate, role-controlled permission

## **Top Features**

- **Collections:** Organise documents into separate collections (for example one per case or project), each searched, explored and questioned on its own.
- **Search & Filter:** Retrieve documents using hybrid (keyword + semantic) search and entity-driven facets, with configurable facet order per collection.
- **Explore:** Navigate documents based on extracted entities and metadata; browse the entities of a whole collection and jump to every mention.
- **Conversational AI:** Ask natural language questions and receive answers grounded in the documents, in three modes: *Standard RAG*, *Agent mode* (several AI agents rewrite the question, retrieve, check the context and verify the citations) and *Deep research* (a long, cited report).
- **Citations and transparency:** Each sentence of an answer links to the passages it comes from; the full prompt can be shown.
- **Pseudonymization:** Choose which entity types to anonymize at upload; switch between anonymized and real names with one global toggle, if your role allows it.
- **Knowledge Consolidation:** Review and refine extracted annotations, and merge duplicate entity clusters with suggestions.
- **Human-in-the-loop (HITL) Approach:** Users can continuously refine system-generated annotations.
- **Access control:** Keycloak single sign-on and a role-based permission system configurable from an admin page.
- **Bring your own LLM:** Any OpenAI-compatible endpoint (local or hosted), configured at install time or from the settings page.

## **Architecture**
![DAVE](./images/architecture.png)



## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Docker** (version 20.10 or higher) with the **Docker Compose v2** plugin
- **Git**
- An **OpenAI-compatible LLM endpoint** (for example a local llama.cpp / vLLM / Ollama server, or a hosted API). DAVE does not ship a language model.
- **NVIDIA GPU** with the NVIDIA Container Toolkit (optional, recommended for the embedding and annotation services). Without a GPU, the installer can generate a CPU-only override.
- At least 8 GB of memory available to Docker (Elasticsearch).

### Installing Docker and Docker Compose

#### On Linux:
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

#### On macOS:
Download and install [Docker Desktop for Mac](https://docs.docker.com/desktop/mac/install/)

#### On Windows:
Download and install [Docker Desktop for Windows](https://docs.docker.com/desktop/windows/install/)

Verify installation:
```bash
docker --version
docker compose version
```

## Project Structure

```
DAVE/
├── frontend/                 # Next.js application: UI and server (API, RAG, agents, uploads)
├── backend/
│   ├── qavectorizer/         # Embedding and (optional) reranking service
│   └── annotationPipeline/   # NER / entity linking / anonymization pipeline (also W3C Web Annotation output)
├── docs/                     # Setup guides (Keycloak, environment variables)
├── install.sh                # Interactive installer (writes .env, optionally starts the stack)
├── docker-compose.yml        # Production stack
├── docker-compose-dev.yml    # Development stack (hot reload, CPU-only)
└── .env.sample               # Commented sample configuration
```

Source code: [github.com/unimib-datAI/DAVE](https://github.com/unimib-datAI/DAVE)

## Setup Instructions

### 1. Get the code

```bash
git clone https://github.com/unimib-datAI/DAVE.git
cd DAVE
git checkout v2.0.0
```

### 2. Run the installer (recommended)

```bash
./install.sh
```

The installer checks the prerequisites and asks only for the values that need a decision:

- deployment mode and hardware (GPU or CPU; without a GPU it can write a `docker-compose.override.yml` that removes the GPU reservation);
- public hostname, port, base path and whether it is served over HTTPS;
- whether login (Keycloak) is required;
- Elasticsearch index name and embedding model;
- the LLM endpoint: base URL (e.g. `http://host:port/v1`), API key and model name;
- the optional annotation / entity-linking / anonymization service URLs.

It generates all secrets and passwords, shows a summary, writes `.env` only after you confirm, and can then run `docker compose build && docker compose up -d` for you. Use `./install.sh --yes` to accept every default non-interactively (secrets are still generated).

### 3. Manual configuration (alternative)

```bash
cp .env.sample .env
# edit .env: at least API_LLM, MODEL_NAME, TEXT_GENERATION_KEY, and every password/secret
docker compose build
docker compose up -d
```

Every variable is commented in `.env.sample` and described in [docs/ENVIRONMENT_VARIABLES.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/ENVIRONMENT_VARIABLES.md). The most relevant groups are:

| Group | Variables | Notes |
|---|---|---|
| LLM | `API_LLM`, `TEXT_GENERATION_KEY`, `MODEL_NAME`, `CHAT_LLM_THINKING` | Any OpenAI-compatible endpoint. Can be changed later from **Settings → LLM**. |
| Authentication | `USE_KEYCLOAK`, `KEYCLOAK_*`, `NEXTAUTH_SECRET`, `NEXTAUTH_URL` | Set `USE_KEYCLOAK=false` for a local test without login. |
| Storage | `MONGO*`, `ELASTIC_INDEX` | Change all default passwords in production. |
| Embeddings | `SENTENCE_TRANSFORMER_EMBEDDING_MODEL`, `SENTENCE_TRANSFORMER_DEVICE`, `TORCH_INDEX_URL` | Default model `ibm-granite/granite-embedding-311m-multilingual-r2`. Changing it requires re-indexing. |
| Reranking | `RERANKER_MODEL`, `RERANKER_BATCH_SIZE` | Disabled by default; set e.g. `BAAI/bge-reranker-v2-m3` to enable it. |
| Retrieval tuning | `RAG_TOP_K`, `RAG_MAX_CHUNKS_PER_DOC`, `RAG_RRF_*`, `RAG_CHUNK_SIZE`, `RAG_CHUNK_OVERLAP` | Defaults work for most collections. |
| Uploads | `UPLOAD_JOB_CONCURRENCY` | Background upload jobs processed in parallel. |
| Annotation services | `ANONYMIZATION_ENDPOINT`, `ANNOTATION_*_URL` | Optional; leave empty if not used. |

### 4. Configure Keycloak (only if login is enabled)

1. Open the Keycloak admin console at `http://<host>:8080` (admin credentials are in `.env`).
2. Follow [docs/KEYCLOAK_SETUP.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/KEYCLOAK_SETUP.md): create the `DAVE` realm and the `dave_client` client, copy the client secret into `KEYCLOAK_SECRET`, and create users and roles.
3. Restart the UI: `docker compose restart ui`.
4. Log in with a user that has the `admin` role and set the role permissions in **Admin → Permissions**.

## Data Ingestion

### 5. Upload documents from the UI

Open a collection and use **Upload documents**. Two formats are accepted:

- **JSON** documents in GateNLP format (text plus annotations);
- **plain text** (`.txt`) files, annotated by the annotation pipeline.

You can choose to anonymize the documents and which entity types to anonymize (leave empty for all). Uploads run as background jobs: you can keep working and follow their progress in the notification center. Each document is stored in MongoDB, then chunked, embedded and indexed in Elasticsearch automatically.

## Accessing the Application

```
http://127.0.0.1:3000/dave
```

(or the hostname, port and base path chosen in the installer).

### Important Note on Localhost

**Note:** If you experience connection issues, use `127.0.0.1` instead of `localhost`.

## Service Ports

| Service | Port | Exposure |
|---|---|---|
| UI (Next.js, also serves the API) | `3000` (`LISTEN_UI`) | public |
| Keycloak | `8080` | public (needed for login) |
| Elasticsearch | `9200` | restrict with a firewall in production |
| QA vectorizer (embeddings / reranking) | `7863` (`QAVECTORIZER_ADDR`) | restrict in production |
| Annotation pipeline | `8002` | localhost only |
| MongoDB | `27018` | localhost only |
| PostgreSQL (Keycloak DB) | `5432` | localhost only |

## Troubleshooting

- **Build fails with `ERR_INVALID_URL`:** `.env` is missing. Run `./install.sh` or `cp .env.sample .env`, then `docker compose build --no-cache ui`.
- **Cannot log in:** check that `KEYCLOAK_SECRET` matches the client secret in Keycloak, then `docker compose restart ui`. For a quick local test, set `USE_KEYCLOAK=false`.
- **No chat answers:** test the endpoint from **Settings → LLM → Test connection**; check `API_LLM` and `MODEL_NAME`.
- **`qavectorizer` or `annotation_pipeline` does not start without a GPU:** rerun `./install.sh` and accept the CPU override, or set `SENTENCE_TRANSFORMER_DEVICE=cpu` and remove the GPU reservation.
- **Elasticsearch exits:** give Docker at least 8 GB of memory.
- **Logs:** `docker compose logs -f <service>` (`ui`, `es`, `mongo`, `keycloak`, `qavectorizer`, `annotation_pipeline`).

## Stopping Services

```bash
docker compose down        # stop
docker compose down -v     # stop and delete all data (volumes)
```

## Updating

```bash
git fetch --tags
git checkout <new version>
docker compose down
docker compose build --no-cache
docker compose up -d
```

See the [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md) for the notes on upgrading from the year-1 version.

## **Commercial Information**

| Organisation (s) | License Nature | License |
|------------------|----------------|---------|
| University of Milano-Bicocca  | Open Source | Apache-2.0 |

## **Expected KPIs**

## **Related Project Links**
| Project Links |
| ------------- | 	
| Software GitHub Repository --> [github.com/unimib-datAI/DAVE](https://github.com/unimib-datAI/DAVE)
| User documentation --> [User documentation](./User%20documentation.md)
| 2nd year release notes --> [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md)

## **Additional Links**

n/a

## **Cite this Work**

Agazzi, R., Alva Principe, R., Pozzi, R., Ripamonti, M., & Palmonari, M. (2025).
DAVE: A Framework for Assisted Analysis of Document Collections in Knowledge-Intensive Domains.
In Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence (IJCAI-25), Demo Track.
https://doi.org/10.24963/ijcai.2025/1246
