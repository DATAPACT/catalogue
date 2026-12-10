### DAVE 2.0.0

- Release date: 2026-12-02
- Repository: https://github.com/unimib-datAI/DAVE
- Release/tag: https://github.com/unimib-datAI/DAVE/releases/tag/v2.0.0
- Release owner/contact: DAVE team, University of Milano-Bicocca (DatAI lab) — https://github.com/unimib-datAI/DAVE/issues
- Previous version: DAVE 1.x (end-of-year 1 release)
- Status: beta

### Summary

DAVE 2.0.0 covers the work done between February and November 2026. The chat can now answer with several AI agents or write a long research report, and every sentence of an answer cites the passages it comes from. Personal data handling is more complete: users choose what to pseudonymize at upload, and who may see real names is decided by a role-based permission system. Documents can be organised into separate collections, each searched, explored and questioned on its own; they are uploaded in the background, entity clusters can be browsed and merged across a whole collection, and any OpenAI-compatible LLM can be used. Operators get a simpler stack (fewer services, an interactive installer). Domain experts, analysts and the administrators who deploy DAVE all benefit.

### Tool update

**Conversational AI**

- Three answer modes, chosen next to the chat input: _Standard RAG_; _Agent mode_ (agents rewrite the question, retrieve from the documents, check the context and verify the citations; default mode); _Deep research_ (splits the question into sub-questions, searches over several rounds and writes a long cited report).
- Sentence-level citations: each sentence of an answer is linked to the chunks it is based on; the passages are highlighted in the document.
- "Show full prompt" for each message; option not to send previous messages to the LLM.
- Hybrid retrieval: dense and full-text rankings merged with Reciprocal Rank Fusion, title boost, per-document chunk limit, optional cross-encoder reranking (off by default). All tunable through `RAG_*` variables.

**LLM configuration**

- One LLM configuration for the whole application, set at install time or from **Settings → LLM** (URL, key, model, system prompt, generation parameters, thinking level), with a _Test connection_ button.
- Works with any OpenAI-compatible endpoint. Requests self-heal: a parameter the server rejects is dropped or renamed and the fix is remembered per endpoint and model.

**Pseudonymization**

- Choose at upload whether to anonymize and which entity types (empty = all); the choice is recorded on the document.
- One global anonymization toggle in the header; search works on both the anonymized and the real-name version; chat answers keep the version used at generation time.
- Batch anonymization; annotations are fully persisted.

**Access control**

- Keycloak single sign-on with background token refresh.
- Role-based permission system: an admin page sets which roles may upload, edit, de-anonymize, chat, use developer mode, etc.; user and role management.

**Collections**

- Documents are organised into separate collections (for example one per case or project). Search, facets, entity browsing and chat all work on the active collection, selected from the collection selector.
- Collections are created from the collections page, documents are uploaded into them, and a whole collection can be downloaded.

**Exploration and knowledge consolidation**

- Entity browser for a whole collection, with navigation to each mention.
- Merge entity clusters, with suggestions based on string similarity, swap/edit, confirmation and feedback.
- Entity types shown exactly as the annotations name them (no fixed taxonomy), with clearly distinct colors per type.
- Faceted search: facets caching, configurable facet order per collection, quality-of-life filter improvements.

**Documents and uploads**

- Background upload jobs (JSON GateNLP or plain text) with a notification center; the user can keep working.
- Refined annotation pipeline service, with a W3C Web Annotation compatible endpoint (`POST /annotate/w3c`).

**Platform**

- Backend refactoring: the document service and most of the vectorizer logic moved into the Next.js server; `qavectorizer` only computes embeddings and reranking. The bundled text-generation service was removed (an external LLM endpoint is used).
- New default embedding model `ibm-granite/granite-embedding-311m-multilingual-r2`.
- Interactive installer `install.sh`.
- Upgraded to Next.js 16, HeroUI (replacing NextUI), zod 4, pnpm; security and performance fixes.
- Playwright end-to-end tests (sign-in, search, chat, agent, deep research, documents, collections, locale) and unit tests.
- English/Italian interface with locale fallback.

### Requirements and compatibility

- Supported platforms/runtimes: Linux (tested), macOS and Windows through Docker Desktop. Docker 20.10+ with Compose v2. Optional NVIDIA GPU with the NVIDIA Container Toolkit; CPU-only deployment supported.
- Dependencies/integrations: MongoDB 4.4, Elasticsearch 8.13, Keycloak 21 with PostgreSQL 15 (all started by Docker Compose); any OpenAI-compatible LLM API; optional external NER, entity-linking and anonymization services.
- Compatibility with previous versions: the `documents` and `text-generation` services were removed and several environment variables changed. The embedding model and chunking changed, so existing indexes must be rebuilt.
- Known limitations: Deep research takes minutes per question. Answer quality depends on the configured LLM.

### Upgrade and migration

Starting version: year-1 DAVE (February 2026).

1. Back up the MongoDB volume (`docker compose exec mongo mongodump ...`) and your `.env`.
2. `git fetch --tags && git checkout v2.0.0`.
3. Run `./install.sh`: it offers your existing `.env` values as defaults and writes the new variables (LLM endpoint, embedding model, reranker, upload settings).
4. `docker compose down && docker compose build --no-cache && docker compose up -d`.
5. Re-index the documents, because the embedding model changed and vectors from different models are not comparable: re-upload them.
6. Log in as an admin and set the role permissions.

Rollback: restore the MongoDB backup and check out the previous commit; the Elasticsearch index must be rebuilt with the previous version.

### Installation and deployment

See the catalogue [README](./README.md#setup-instructions). In short:

```bash
git clone https://github.com/unimib-datAI/DAVE.git
cd DAVE
./install.sh          # writes .env, optionally builds and starts the stack
# or: cp .env.sample .env && docker compose build && docker compose up -d
```

If login is enabled, configure Keycloak following [docs/KEYCLOAK_SETUP.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/KEYCLOAK_SETUP.md), then `docker compose restart ui`. Open `http://127.0.0.1:3000/dave` and upload documents from a collection page.

### Security, privacy, and data handling

- All documents, annotations, users' chat ratings and settings are stored in the operator's MongoDB and Elasticsearch; nothing is sent to UniMiB.
- Document text and retrieved passages are sent to the configured LLM endpoint. Use a self-hosted model, or a provider whose terms you accept, for personal or confidential data. Pseudonymized text can be used for generation.
- Pseudonymization is done at upload by the configured anonymization service; seeing real names requires the de-anonymize permission.
- Access control by Keycloak (OIDC) and role-based permissions. The installer generates all secrets; operators must keep `.env` private, change default passwords, put the UI behind HTTPS and restrict access to Elasticsearch, the vectorizer and Keycloak admin.
- The LLM API key set from the settings page is stored server-side.

### Documentation

- Tool description: [docs/README.md](./README.md)
- User guide: [User documentation](./User%20documentation.md) (includes the PDF user guide)
- API/technical reference: [Environment variables](https://github.com/unimib-datAI/DAVE/blob/development/docs/ENVIRONMENT_VARIABLES.md)

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
