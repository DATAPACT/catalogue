### SemT-X (SemT-UI + SemT-backend) v2.0.0

- Release date: 2026-12-04
- Repository: [https://github.com/DATAPACT/SemT-X](https://github.com/DATAPACT/SemT-X) (catalogue); code in [I2Tunimib/I2T-backend](https://github.com/I2Tunimib/I2T-backend) and [I2Tunimib/I2T-frontend](https://github.com/I2Tunimib/I2T-frontend)
- Release/tag: [SemT-backend v2.0.0](https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0), [SemT-UI v2.0.0](https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0)
- Release owner/contact: University of Milano-Bicocca – I2Tunimib team, via GitHub issues ([backend](https://github.com/I2Tunimib/I2T-backend/issues), [UI](https://github.com/I2Tunimib/I2T-frontend/issues))
- Previous version: v1.0.0 (SemT-backend 2026-02-04, SemT-UI 2026-02-06)
- Status: beta

### Summary
SemT-X v2.0.0 adds new enrichment services (LLM-based modification and reconciliation, pseudonymisation, named-entity recognition, routing and more). It also adds compliance checks as a new pluggable service category, demonstrated by a GDPR check based on the Data Privacy Vocabulary (DPV). The GDPR check is a demo implementation and does not guarantee compliance. The enrichment pipeline of each table can now be viewed as a graph and edited step by step. Datasets and tables can be shared with controlled access. Data stewards and analysts who prepare data for sharing benefit most. Operators get an OpenAPI specification and clearer configuration through environment variables.

### Tool update

**New and changed capabilities**

- **Compliance services (demo).** Compliance checks are a new pluggable service category: custom compliance services can be added like any other SemT-X service and are listed by `GET /api/config` (`complianceServices`). The included GDPR check is a demo. It is an LLM-assisted classification of columns with DPV categories and suggested actions. The results are shown in column headers and included in schema reports and exports (backend `dbaa8a3`, `e4a5e76`, `8276003`, `aed8941`; UI `4d7ea039`, `12f4a45a`).
- **Access control.** Owner/editor/viewer access lists for each dataset and table. Nothing is public by default. A table either inherits the dataset's access list or is restricted, and the most restrictive setting applies. New `/acl` routes and UI dialogs (backend `1510f64`, `a2a4076`; UI `173d9aee`, `ec5d5c0f`).
- **Table locking.** Only one user edits a table at a time, and other users see it read-only. Locks expire after 30 minutes and can be force-released (backend `6f084cf`; UI `a939169b`, `cf0e436f`).
- **Pipeline visualization and editing.** The enrichment pipeline of a table is shown as a graph of operations and their dependencies. Users can redo a step, delete a step, restore an earlier state and recompute the downstream steps (backend `260d48a`; UI `9c7e4f25`, `6903f6ec`).
- **Schema annotation and reports.** Column types and properties during extension; schema.org property lists; QUDT units and XSD formats. Schema reports can be exported as JSON, HTML or Markdown (backend `900ec5a`, `7aea45e`; UI `36172806`, `d08c3fa2`, `822ce2a9`).
- **New services:**
  - LLM modifier and LLM Wikidata reconciler
  - Regular-expression modifier
  - In-place pseudonymisation
  - Named-entity text annotator
  - OpenStreetMap/OSRM routing
  - Coordinate truncation
  - Alternative Alligator mode
- **User interface:**
  - Dashboard grid, graph and raw views, dataset statistics, and renaming of datasets and tables
  - Resizable columns
  - Polling fallback when websockets are unavailable
  - In-app tutorials
- **Developer and operator:**
  - Swagger/OpenAPI documentation at `/api/docs` (backend `b418ea5`)
  - The pipeline generator (formerly the separate SemT-parser) is now built into the backend, so it no longer needs to be installed separately (backend `5c56745`)
  - Unit tests (Vitest) and end-to-end tests (Playwright)
  - Frontend store and API layer refactored

**Fixes (selection)**

- Reconciliation is recomputed correctly after an earlier step is deleted.
- Fixed delayed metadata from the Alligator reconciler, and fixed GeoNames column types, OpenStreetMap coordinates and date formatting.
- Fixed edge cases when uploading datasets and parsing tables that contain compliance information.
- UI: fixed changes to cell matches, crashes when filtering, row selection after deletion, and duplicate dataset/table names.

**Removed or deprecated**

- The deep-learning column classifier service has been removed.
- The `/api/full-annotation` route and `POST /api/dataset/:id/table/:id/code` have been removed.

### Requirements and compatibility
- Supported platforms/runtimes:
  - Any Linux, macOS or Windows host with Docker and Docker Compose. The images are based on Node.js 20.
  - Without Docker: Node.js 20, plus Python 3 with spaCy (`en_core_web_sm`) for the backend.
  - The UI runs in current desktop browsers (Chrome, Firefox, Edge, Safari).
- Dependencies/integrations:
  - No database is needed: data is stored as JSON files.
  - Main libraries: Express and Socket.IO 4 (backend); React 18, MUI 7, Redux Toolkit and keycloak-js 26 (UI).
  - Optional integrations, configured through environment variables:
    - Keycloak (OpenID Connect)
    - An OpenAI-compatible LLM endpoint
    - Enrichment services: Alligator, LamAPI, Mantis, LionLinker, Wikidata, GeoNames, HERE, OSRM, Open-Meteo
    - SemT-Py, for programmatic access
- Compatibility with previous versions:
  - Most dataset and table API routes now need an authenticated user and check the access lists. API clients written for v1.0.0 must send a token.
  - The data model of datasets and tables has changed (access lists replace `visibility`). Existing data must be migrated (see below).
  - `GET /api/config` returns new keys (`complianceServices`, `annotationQuickViewUrl`).
  - The SemT-UI v2.0.0 must be used with the SemT-backend v2.0.0.
- Known limitations:
  - Table locks are kept in memory and are released when the backend restarts.
  - Compliance support is a demo implementation and covers only the GDPR. Other regulations (DGA, Data Act, AI Act) are not covered. Reports are LLM-assisted and may be incomplete or wrong. They do not guarantee compliance, are not legal advice, and must be reviewed by a qualified person.

### Upgrade and migration
Starting version: v1.0.0.

1. Stop the backend and back up its `public/` folder. It contains the users, datasets, tables and logs.
2. Check out the v2.0.0 tag of both repositories.
3. Migrate dataset access lists: `node src/scripts/migrate-datasets-acl.js` (run in the backend folder). This replaces dataset `visibility` with `viewers` and `editors` lists, and makes each owner an editor.
4. Give the system role `admin` or `editor` in `users.info.json` to users who should be able to edit shared datasets.
5. Add the new environment variables you need to the backend `.env`: `ANNOTATION_QUICKVIEW_URL` and `LLM_*`.
6. Rebuild and restart both containers (`docker compose up -d --build`).

Rollback: restore the `public/` backup and redeploy v1.0.0. Data written by v2.0.0 cannot be used by v1.0.0 without restoring the backup.

### Installation and deployment
SemT-X installation requires SemT-UI and SemT-backend. SemT-Py (Python library) is optional. Pipeline generation is built into SemT-backend.

### Requirements

Docker with Docker Compose, and Git. Node.js 20 (and Python 3 for the backend) is only needed to run the components without Docker.

### Software

- SemT-backend v2.0.0: [https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0](https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0)
- SemT-UI v2.0.0: [https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0](https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0)

### Summary of installation steps

1. Clone and configure SemT-backend, then start it with Docker Compose.
2. Clone SemT-UI, point it to the backend API, then start it with Docker Compose.
3. Open the UI in a browser and log in.

### Detailed steps

**1. SemT-backend** (REST API, default port 3003)

```bash
git clone https://github.com/I2Tunimib/I2T-backend.git
cd I2T-backend
cp .env-sample .env        # then edit .env (see below)
docker compose up -d --build
```

The backend stores datasets, tables, users and operation logs as JSON files in its `public/` folder, so no database is needed. A default user is created on first start. The main `.env` settings are:

- Core: `API_PORT`, `JWT_SECRET`, `FRONTEND_URL`, `BACKEND_URL`
- Optional Keycloak login: `KEYCLOAK_*`
- Optional LLM features (compliance reports, LLM modifier and reconciler): `LLM_ADDRESS`, `LLM_KEY`, `LLM_MODEL`, `LLM_PROVIDER`
- Optional enrichment services (e.g. `ALLIGATOR`, `LAMAPI`, `GEONAMES`, `HERE_API_KEY`): see the backend README and the [configuration guide](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/config/)

**2. SemT-UI** (web application, served by nginx)

```bash
git clone https://github.com/I2Tunimib/I2T-frontend.git
cd I2T-frontend
cp .env-sample .env        # set VITE_BACKEND_API_URL, e.g. http://localhost:3003/api
docker compose up -d --build
```

The UI is available at `http://localhost:3000` (or the port set in `PORT`). `VITE_*` variables are read when the image is built, so rebuild the image after changing them. The rest of the runtime configuration is fetched from the backend (`GET /api/config`).

For production, put both components behind an HTTPS reverse proxy and expose only the API routes of the backend. Do not serve the backend `public/` data folder directly.

Detailed steps: [deployment guide](https://i2tunimib.github.io/I2T-docs/technical-manual/deploy/) and the README of each repository.

### Security, privacy, and data handling
- **Authentication:** local accounts with JWT tokens (signed with `JWT_SECRET`), or Keycloak (OpenID Connect).
- **Access control:** new in this release, owner/editor/viewer lists for each dataset and each table, enforced by the backend.
- **Data storage:** all data is stored on the operator's server, in the backend `public/` folder. This covers user accounts, dataset and table metadata, table contents and operation logs (`public/logs`). There is no automatic retention or deletion; operators set their own retention and backup policy.
- **External services:** table content is sent outside the server only when a user runs a service that needs it, and only to the endpoints the operator configured:
  - Reconciliation and extension services (e.g. Wikidata, GeoNames, HERE, OSRM, Open-Meteo, Alligator, LamAPI)
  - The LLM endpoint, used by compliance reports, the LLM modifier and the LLM reconciler
  - The pseudonymisation and RDF-export services
- **Operator responsibilities:**
  - Choose LLM and enrichment providers that fit the GDPR status of the data, or use self-hosted endpoints for personal data.
  - Use HTTPS and a reverse proxy.
  - Restrict CORS to the UI origin.
  - Never expose the backend `public/` folder.
  - Use a strong `JWT_SECRET`, and prefer Keycloak for multi-user deployments.
  - Keep `.env` files out of version control.

### Documentation
- Tool description: [docs/README.md](./README.md)
- User guide: [User documentation](./User%20documentation.md) and [https://i2tunimib.github.io/I2T-docs/](https://i2tunimib.github.io/I2T-docs/)
- API/technical reference: OpenAPI/Swagger at `<backend-url>/api/docs`; [REST API routes](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/api-specifications/routes-overview/); [technical manual](https://i2tunimib.github.io/I2T-docs/technical-manual/introduction/)

### Demo and media (if available)
- Demo video: GDPR compliance feature [https://www.youtube.com/watch?v=ZqcuemO53bA](https://www.youtube.com/watch?v=ZqcuemO53bA); general tutorial [https://www.youtube.com/watch?v=XMfRQueX48M](https://www.youtube.com/watch?v=XMfRQueX48M).

## Acknowledgements
The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
