### CPS (CounteR Pseudonymization Tool) V.2

- Release date: 2026-11-11
- Repository (API): https://github.com/DATAPACT/counteR-pseudonymization-tool
- Repository (UI): https://github.com/DATAPACT/cps-ui
- Release/tag: N/A — no formal GitHub releases are published in the repositories
- Release owner/contact: [ASSIST Software](https://assist-software.net/)
- Previous version: [V.1 baseline](https://github.com/DATAPACT/counteR-pseudonymization-tool/commit/0b7237a4cc2ccbecf5c38925ed4c85b59513766f) (string/batch encrypt–decrypt service before CSV, PDF, Keycloak and audit enhancements)
- Status: stable
- Live demo: https://dp.assistcloud.net/cps

### Summary

CPS is a Quarkus-based encryption and pseudonymization service that abstracts HashiCorp Vault Transit, together with a React frontend ([cps-ui](https://github.com/DATAPACT/cps-ui)) for interactive use. Its main capabilities include single-value and batch encrypt/decrypt, CSV column pseudonymization and depseudonymization, LLM-assisted PDF entity detection and tokenisation, Keycloak/OIDC protection of all transit endpoints, and a structured audit trail for accountability.

The 2026 developments significantly extend the service beyond basic string encryption: they introduce CSV file workflows, a Keycloak-secured web UI for encrypt/decrypt and CSV processing, PDF pseudonymization with selectable local or cloud LLMs, Keycloak authentication aligned with DataPACT, CORS configuration for UI clients, Docker Compose deployment with durable audit log volumes, and privacy-preserving audit logging that records metadata only.

These developments benefit organisations and developers working with GDPR-oriented pseudonymization, privacy-by-design pipelines, structured document processing and secure integration with Vault and Keycloak.

### Tool update

The following developments are recorded in the 2026 changelog, in chronological order:

**January 2026**
- 26 January *(API)*: Introduced a new endpoint for encrypting selected fields in a CSV document (`POST /transit/encrypt/csv`).

**February 2026**
- 5 February *(API)*: Added a CSV decrypt endpoint (`POST /transit/decrypt/csv`) and improved Swagger/OpenAPI documentation.
- 17 February *(API)*: Updated CORS policies to support UI clients.
- 26 February *(API)*: Refined expected KPIs for privacy-preserving pseudonymization.

**April 2026**
- 3 April *(UI)*: Released the initial CPS frontend (`cps-ui`): a React + Vite application with Keycloak login (PKCE), protected routes, Encrypt/Decrypt tabs, CSV file upload (drag-and-drop), field input lists, and API calls to the CPS encrypt/decrypt CSV endpoints.
- 3 April *(UI)*: Added CSV parsing and an in-browser table preview (`CsvTableViewer`) with download of the processed result.

**July–September 2026**
- 3 July *(UI)*: Added Dockerfile and nginx configuration for production builds of the frontend.
- 29 July *(API)*: Implemented LLM-based GDPR entity detection and Vault tokenisation for PDF files (`POST /transit/encrypt/pdf` and `POST /transit/decrypt/pdf`), with support for primary (local) and secondary (cloud) OpenAI-compatible LLM backends.
- 23 September *(API)*: Implemented Keycloak/OIDC authorization as a Quarkus OIDC resource server; all `/transit/*` endpoints require a valid access token, and `GET /key` additionally requires the `admin` role.

**October 2026**
- 28 October *(API)*: Implemented structured logging and audit trail for every CPS tool call (success, failure and denied access), with request correlation via `X-Request-Id`, dedicated audit log file and privacy-safe field policy (no plaintext, ciphertext, tokens, usernames, emails or IP addresses).

### Requirements and compatibility

- Supported platforms/runtimes:
  - Java 11+ (Maven compiler release 11); Docker image builds with OpenJDK 17 (UBI8).
  - Quarkus 2.10.0.Final.
  - Node.js / Vite for building the React frontend (`cps-ui`).
  - Docker and Docker Compose for containerised deployment of API and UI.
  - A web browser for the CPS UI and the OpenAPI/Swagger UI.

- Dependencies/integrations:
  - HashiCorp Vault with `userpass` authentication and the `transit` secrets engine enabled.
  - Keycloak (or compatible OIDC provider) for bearer-token validation on protected endpoints and for UI login.
  - Optional OpenAI-compatible LLM endpoints for PDF entity detection (local/primary and cloud/secondary).
  - Maven dependencies managed via the Quarkus BOM in `pom.xml`.
  - Frontend stack: React, Vite, Tailwind CSS.

- Compatibility with previous versions:
  - Existing single-value and batch encrypt/decrypt endpoints remain available. Callers must now supply a valid Keycloak access token on `/transit/*` and `/key` requests. CSV and PDF endpoints are additive.

- Known limitations:
  - Vault Transit key material and Keycloak client secrets must be provisioned outside the application; misconfiguration of Vault or OIDC prevents startup or rejects all protected calls.

### Upgrade and migration

Existing deployments that previously called the API without authentication must obtain Keycloak tokens and configure the service as an OIDC resource server before upgrading.

For existing deployments, it is advisable to:
- Provision Keycloak clients (`encryption-service` confidential client and a UI client with audience mapper) and set `KEYCLOAK_*` and `CORS_ORIGINS` environment variables.
- Confirm Vault `userpass` and `transit` configuration still match `VAULT_*` settings.
- If using PDF pseudonymization, configure `llm-primary` / `llm-secondary` REST client URLs and optional `CLOUD_LLM_API_KEY`.
- Mount or retain the audit log volume (`AUDIT_LOG_PATH`, default `logs/audit.log`) so the trail survives container recreation.
- Re-test encrypt/decrypt, CSV and (where used) PDF flows against Swagger UI with a fresh access token (`scripts/get-token.sh`).
- Back up existing configuration and any persisted mapping or deployment state before replacing a deployed version.

### Installation and deployment

**Docker Compose installation**

The repository provides a Docker Compose deployment that exposes the service on port 8081 by default.

1. Make sure Docker is installed and running.
2. Configure environment variables (Vault, Keycloak, CORS; optionally LLM endpoints). See the root `README.md` and `deployment/README.md`.
3. Navigate to the repository root (or the deployment directory used on the host).
4. Run:

   `docker compose up -d`

5. Verify health:

   http://localhost:8081/q/health

6. OpenAPI / Swagger UI (when enabled by the Quarkus build):

   http://localhost:8081/q/swagger-ui/

Optional nginx reverse proxy can be started with the Compose `with-nginx` profile (ports 80/443).

**Manual installation (Quarkus / Maven)**

Requirements:
- JDK compatible with the project (Java 11+).
- HashiCorp Vault configured as described in the README.
- Keycloak realm and clients for OIDC (unless temporarily disabled for local tests).

Run in development mode:

```shell
./mvnw compile quarkus:dev
```

Package and run:

```shell
./mvnw package
java -jar target/quarkus-app/quarkus-run.jar
```

Further Vault setup instructions (including a local Vault Docker configuration) are in the root `README.md` and `docs/README.md`.

**Configuration**

Principal environment variables:

- `VAULT_URL`
- `VAULT_USER`
- `VAULT_PASSWORD`
- `VAULT_ENCRYPTION_KEY_NAME`
- `KEYCLOAK_URL`
- `KEYCLOAK_REALM`
- `KEYCLOAK_CLIENT_ID`
- `KEYCLOAK_CLIENT_SECRET`
- `CORS_ORIGINS`
- `AUDIT_LOG_PATH` (optional; default `logs/audit.log`)
- `CLOUD_LLM_API_KEY` (optional; secondary/cloud LLM)
- LLM primary/secondary base URLs via Quarkus REST client configuration (`LLM_MODEL_ENDPOINT`, `LLM_MODEL_ADDRESS` / `application.yml`)

### Security, privacy, and data handling

All `/transit/*` endpoints require a valid Keycloak access token; `GET /key` additionally requires the `admin` role. Unauthenticated requests receive **401**; authenticated callers without the required role receive **403**. Health (`/q/health`) and OpenAPI/Swagger endpoints remain public.

Every CPS tool call produces one JSON audit event (who, which tool, when, outcome) written to the `audit` category and to a dedicated file. Request and response content are never logged: no plaintext, ciphertext, Vault tokens, CSV/PDF contents, detected entities, access tokens or secrets. Callers are identified only by Keycloak `sub` (user id); username, email and IP address are not logged.

Error responses avoid leaking internal detail (generic 500 with request reference; caller-oriented 400 messages). Operators should deploy the service in a controlled environment with Vault and Keycloak reachable over trusted networks, and should treat cloud LLM routing as a data-processing decision under applicable privacy rules.

### Documentation

- Hosted user documentation: https://dp.assistcloud.net/documentation — search for the **CPS** tool and click **View documentation**
- Tool description (API): https://github.com/DATAPACT/counteR-pseudonymization-tool/blob/main/README.md
- Frontend application (UI): https://github.com/DATAPACT/cps-ui
- Docs overview / install notes: https://github.com/DATAPACT/counteR-pseudonymization-tool/blob/main/docs/README.md
- Logging and audit: https://github.com/DATAPACT/counteR-pseudonymization-tool/blob/main/docs/logging-audit.md
- Azure / Docker deployment: https://github.com/DATAPACT/counteR-pseudonymization-tool/blob/main/deployment/README.md

### Demo and media

- Live demo (UI): https://dp.assistcloud.net/cps
- Hosted user documentation: https://dp.assistcloud.net/documentation — search for the **CPS** tool and click **View documentation**
- Frontend source: https://github.com/DATAPACT/cps-ui
- API source and OpenAPI: run the service locally or via Docker Compose, then use Swagger UI and `scripts/get-token.sh` to obtain a Keycloak token for authorized calls.

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
