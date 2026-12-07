# User Documentation

The main documentation for the **DataPACT User toolkit** (UI + API) is linked below:

* Hosted documentation on the DataPACT portal [here](https://dp.assistcloud.net/documentation)

* Platform documentation on the DataPACT portal [here](https://dp.assistcloud.net/documentation?tab=platform)

* General overview, architecture and KPIs [here](./README.md)

* User toolkit API README (auth, settings, documentation, files, scenarios, testing) [here](https://github.com/DATAPACT/toolbox-api/blob/main/README.md)

* Live portal [here](https://dp.assistcloud.net)

* User toolkit UI repository [here](https://github.com/DATAPACT/toolbox-ui)

* User toolkit API repository [here](https://github.com/DATAPACT/toolbox-api)

* 2nd Year Release Summary [here](./2nd%20Year%20Release%20Summary.md)

* 2nd Year Technical Release [here](./2nd%20Year%20Technical%20Release.md)

## Components

| Component | What it is | Who uses it |
|-----------|------------|-------------|
| **User toolkit UI** | Web portal at [dp.assistcloud.net](https://dp.assistcloud.net) | End users, authors, admins |
| **User toolkit API** | Backend REST API (Swagger when deployed) | Portal (via API calls); integrators |

## Quick start (UI)

1. Open the live portal: [https://dp.assistcloud.net](https://dp.assistcloud.net)
2. Sign in with Keycloak using your DataPACT credentials.
3. Use the sidebar to open **Platform documentation**, **Tool documentation**, **Files**, **Settings**, **Scenarios**, or an embedded partner tool.
4. To try a multi-tool workflow: open **Scenarios** → create a scenario (manually or with the **Scenario Assistant**) → start a run and review **Logs**.
5. Optional: in **Settings**, store a personal LLM API key for the assistant (encrypted by the API when `SETTINGS_ENC_KEY` is configured).

## Quick start (API)

1. Run the API locally (`docker-compose up` in [toolbox-api](https://github.com/DATAPACT/toolbox-api)) or use the deployed environment.
2. Open Swagger: `http://localhost:8080/swagger/index.html` (local) or your cluster Swagger URL.
3. Obtain a Keycloak access token and call protected endpoints (settings, files, documentation, scenarios, assist, users).

## What you can do

### In the User toolkit UI

| Area | Description |
|------|-------------|
| Tool access | Open integrated tools from the menu; trusted iframes can receive an SSO token. |
| Documentation | Browse and (with the right roles) author tool and platform documentation. |
| Files | Upload, list, download and delete files. |
| Settings / profile | Preferences and optional personal LLM keys; admins manage users and roles. |
| Scenarios | Compose tool steps, run scenarios, inspect logs. |
| Scenario Assistant | Chat UI to propose tools and steps from a natural-language goal. |

### In the User toolkit API

| Area | Description |
|------|-------------|
| Auth | Validate Keycloak JWTs on protected routes. |
| Catalog & docs | Serve/store tool_documentation and platform markdown; index for RAG. |
| Files | MinIO-backed upload/download/delete with user scoping. |
| Scenarios | CRUD, runs, log events; Loki correlation of tool/edge traffic. |
| Assist / RAG | Hybrid retrieval + LLM draft generation; encryption of personal keys; guards. |
| Admin / menu | User lifecycle APIs; cached menu for the sidebar. |

## Screenshots / diagrams

### Portal overview

![DataPACT User toolkit overview](./images/datapact-toolbox.png)

### Architecture overview

![User toolkit architecture](./images/toolbox-ui-diagram.png)

Additional UI screenshots (login, scenarios, documentation authoring) can be added under `docs/images/` as they are captured from the live portal.
