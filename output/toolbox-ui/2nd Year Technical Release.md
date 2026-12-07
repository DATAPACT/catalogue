### DataPACT User toolkit V.2

- Release date: 2026-12-04
- Repository (UI): https://github.com/DATAPACT/toolbox-ui
- Repository (API): https://github.com/DATAPACT/toolbox-api
- Release/tag: N/A — no single formal GitHub release tags the full M13–M24 feature set; track `main` on both repositories
- Release owner/contact: [ASSIST Software](https://assist-software.net/)
- Previous version: early 2026 portal baseline (static/menu-driven UI before Keycloak hardening, documentation catalog, scenarios, RAG assistant and admin APIs)
- Status: stable (shared platform / sandbox)
- Live demo: https://dp.assistcloud.net

### Summary

The DataPACT **User toolkit** combines a Next.js portal ([User toolkit UI](https://github.com/DATAPACT/toolbox-ui)) with a Go/Gin REST backend ([User toolkit API](https://github.com/DATAPACT/toolbox-api)). Its main capabilities include Keycloak SSO, Traefik ingress, embedding of partner tools via iframes with an SSO token bridge, MinIO file management, user settings (including AES-256-GCM encryption of personal LLM API keys on the API), a role-gated tool and platform documentation catalog, API-driven menus, scenario create/edit/run with correlated logs, and an AI Scenario Assistant using hybrid RAG over official tool and platform documentation.

The 2026 developments significantly extend the User toolkit beyond basic navigation: they introduce centralized authentication and JWT validation, documentation authoring and catalog APIs, scenario orchestration, Loki-based correlation of tool traffic into scenario run logs, admin user management, and LLM embedding/rebuild and assistant guardrails. Deployments target AKS via Helm, with MongoDB, MinIO and Keycloak as shared platform services.

These developments benefit organisations and developers working with multi-tool compliance workflows, sandbox validation, scenario composition and secure integration of DataPACT tools through one human interface.

### Tool update

The following developments are recorded in the 2026. Items are tagged **(UI)** for the User toolkit UI and **(API)** for the User toolkit API.

**February 2026**
- 9 February *(UI)*: Added CI/CD pipeline (build to ACR + Helm deploy to AKS) and initial menu/tool wiring.
- 11–13 February *(UI)*: Added toolkit documentation pages, homepage and branding assets under `docs/`.

**March 2026**
- 6–7 March *(UI)*: Expanded multi-page navigation, collapsible menu and documentation / tools tutorial pages.
- 17 March *(UI)*: Redesigned documentation, platform documentation, settings and profile UI.
- 18–25 March *(UI)*: Implemented Keycloak authentication, token refresh and `SSOTokenBridge` for iframe SSO token passing.
- 20–26 March *(API)*: Initial User toolkit API skeleton with settings API and tool documentation endpoints; Keycloak-oriented JWT validation on protected routes.

**April 2026**
- 1 April *(UI)/(API)*: Added tools and platform documentation UI; file management (upload, list, download, delete, drag-and-drop) with MinIO-backed storage on the API.
- 3–7 April *(UI)/(API)*: Profile support; API ingress and MinIO public URL / policy updates; Keycloak realm/client Helm wiring.
- 8–18 April *(UI)*: Tool documentation images and related UI fixes.

**June 2026**
- 29–30 June *(UI)/(API)*: Introduced scenarios — UI for list, create/edit, detail and run controls; API scenarios CRUD and run/log subsystem.

**July 2026**
- 2–21 July *(UI)/(API)*: AI Scenario Assistant chat UI; RAG over documentation on the API with personal OpenAI key toggle in settings; AES-256-GCM encryption for personal LLM API keys on the API; admin create-user (Settings UI + `POST /api/users`).
- 8–9 July *(UI)/(API)*: Extended profile settings; SSO iframe allowlist updates for partner tool origins.
- 22–28 July *(API)*: Assist diversification and chat templates; tool-doc `iframe_url` and by-test-url lookup.
- 28 July *(UI)*: Resolve tool iframe URLs from the User toolkit API; settings support for registering users in external tools.

**August 2026**
- 3–5 August *(UI)/(API)*: Role-gated tool documentation writes (`tool_documentation_write`); platform documentation as markdown pages with image library; retired separate tools collection — **tool_documentation** is the catalog on the API.
- 24 August *(UI)/(API)*: Scenario run correlation — stamp tool iframes with run params (UI); correlate tool/edge traffic into scenario run logs via Loki (API; Traefik access logs).
- 28 August *(UI)/(API)*: Per-user / per-tool exclusion list and related list-users endpoint.

**September 2026**
- 8 September *(UI)/(API)*: Admin user management surface (UI); admin query, edit, delete and realm-roles APIs.
- 22–23 September *(UI)/(API)*: Official tool and platform documentation made available to the Scenario Assistant so recommendations draw on maintained product guides (API); API-driven sidebar menu — UI consumes `GET /api/menu` (MongoDB-backed, cached); profile attributes on admin user API; SSO bridge allowlist updates (e.g. LexAlign, KubePipe).
- 25 September *(API)*: Unified LLM base URL handling, re-embed API and JSON hardening for assistant/RAG pipelines.

**October–November 2026**
- 21 October *(API)*: LLM catalog seed and LLM management.
- 23 October *(API)*: Per-user walkthrough state in settings.
- 29 October *(API)*: Personal-key users can choose LLM provider and model.
- 2 November *(API)*: Context-aware assist input guard and retry of failed turns.

### Requirements and compatibility

- Supported platforms/runtimes:
  - Node.js (Next.js App Router) for User toolkit UI; Docker image for AKS.
  - Go (see toolbox-api README for the version used in CI) for User toolkit API.
  - Docker / Docker Compose for local API + MongoDB + MinIO.
  - Kubernetes (AKS) with Helm for shared deployment.
  - A modern web browser for the portal.

- Dependencies/integrations:
  - Keycloak (OIDC) for portal login (NextAuth.js) and API JWT validation (`keyfunc` / JWKS).
  - MongoDB for settings, documentation, scenarios, menu and related metadata (API).
  - MinIO (S3-compatible) for user files and documentation images (API).
  - Traefik ingress class for TLS and routing (`helm/values.yaml`: `className: traefik`).
  - Optional OpenAI-compatible LLM endpoints for Scenario Assistant embeddings and generation (API).
  - Loki (optional/configured) for scenario edge/tool log correlation (API).

- Compatibility with previous versions:
  - Existing iframe tool embedding remains; tools must be registered in the **tool_documentation** catalog (including `iframe_url`). Callers of older “tools collection” assumptions must migrate to the documentation catalog APIs.
  - Scenario and assist APIs are additive relative to the early-2026 settings/docs/files baseline.

- Known limitations:
  - Not all planned partner tools are redeployed on the shared platform (~27 of 31 reported in project materials); remaining tools continue under the deployment KPI track.
  - Use-case–specific sandbox completion and formal UC validation continue under WP5 beyond this release snapshot.
  - Personal LLM keys require `SETTINGS_ENC_KEY` (AES-256-GCM); if encryption is not configured, personal-key storage is disabled. Provider mismatch falls back to the system key (fail-open).
  - SSO token posting to iframes is limited to trusted hosts (e.g. `*.dp.assistcloud.net` / configured allowlist).

### Upgrade and migration

Existing deployments that used a menu-only or unauthenticated portal should enable Keycloak, Traefik ingress and the User toolkit API before relying on scenarios or the assistant.

For existing deployments, it is advisable to:
- Set Keycloak issuer/client secrets and NextAuth / API JWKS configuration; confirm Traefik ingress hosts and TLS.
- Provision MongoDB and MinIO; migrate tool entries into **tool_documentation** (with `iframe_url`) if still using a legacy tools collection.
- Set `SETTINGS_ENC_KEY` (base64 of 32 bytes) before enabling personal LLM keys.
- Configure LLM env vars (`LLM_*` / OpenAI-compatible base URL and models) and, if used, Loki selectors for scenario log correlation on the API.
- Re-test login, iframe SSO, file upload, documentation authoring, scenario run/logs and Scenario Assistant against the live portal.
- Back up MongoDB and MinIO data and Helm values (including secrets) before replacing a deployed version.

### Installation and deployment

**User toolkit UI (Helm / AKS)**

The UI repository provides Helm charts under `helm/` (Traefik ingress, deployment, MongoDB templates as used by the stack).

1. Configure `helm/values.yaml` and secrets (NextAuth, Keycloak, API base URL).
2. Build/push the UI image via the project CI or locally.
3. Deploy with Helm to the target AKS namespace.
4. Verify https://dp.assistcloud.net (or your configured host) and Keycloak login.

**User toolkit API (Docker Compose / Helm)**

1. Make sure Docker is installed and running (local) or use the API Helm/CI pipeline for cluster deploy.
2. Configure environment variables (MongoDB, MinIO, Keycloak, optional LLM and Loki). See the [toolbox-api README](https://github.com/DATAPACT/toolbox-api/blob/main/README.md).
3. Local quick start:

   `docker-compose up`

4. Verify health and Swagger:

   - http://localhost:8080/health
   - http://localhost:8080/swagger/index.html

**Configuration**

Principal environment variables:

- UI: `NEXTAUTH_*`, `KEYCLOAK_ISSUER`, `BASE_LOGIN_URL`, `NEXT_PUBLIC_API_BASE_URL`, `NEXT_PUBLIC_ALLOWED_IFRAME_ORIGINS`
- API: MongoDB connection, MinIO endpoints/credentials, Keycloak JWKS/issuer, `SETTINGS_ENC_KEY`, `LLM_*` / embedding model, optional `LOKI_*`

### Security, privacy, and data handling

Portal routes and API requests require authenticated sessions/JWTs validated against Keycloak. Embedded tools receive SSO tokens only when the iframe origin is trusted. Personal LLM API keys are encrypted at rest with AES-256-GCM on the API; keys are not written to application logs. File access is scoped by owning user via MinIO paths and API checks. Scenario log correlation pulls Traefik/tool lines from Loki with run stamps; operators should treat log retention and Loki access as operational controls.

Deploy the stack in a controlled environment with Keycloak, MongoDB and MinIO reachable over trusted networks. Treat cloud LLM routing as a data-processing decision under applicable privacy rules.

### Documentation

- Hosted portal documentation: https://dp.assistcloud.net/documentation
- UI docs overview: https://github.com/DATAPACT/toolbox-ui/blob/main/docs/README.md
- API README: https://github.com/DATAPACT/toolbox-api/blob/main/README.md
- 2nd Year Release Summary: https://github.com/DATAPACT/toolbox-ui/blob/main/docs/2nd%20Year%20Release%20Summary.md
- 2nd Year Technical Release: https://github.com/DATAPACT/toolbox-ui/blob/main/docs/2nd%20Year%20Technical%20Release.md
- User documentation index: https://github.com/DATAPACT/toolbox-ui/blob/main/docs/user_documentation.md

### Demo and media

- Live portal: https://dp.assistcloud.net
- Authentication: https://auth.dp.assistcloud.net
- Architecture diagram (repo): [docs/images/toolbox-ui-diagram.png](./images/toolbox-ui-diagram.png)
- Portal overview image: [docs/images/datapact-toolbox.png](./images/datapact-toolbox.png)

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
