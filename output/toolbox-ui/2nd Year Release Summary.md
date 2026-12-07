## A Unified Portal for Compliance-Aware Data and AI Tooling

**DataPACT User toolkit V.2** is now available. It helps compliance officers, data stewards, privacy engineers and technical users to access, configure and combine DataPACT tools through a single authenticated portal. The User toolkit consists of two components:

- **User toolkit UI** ([toolbox-ui](https://github.com/DATAPACT/toolbox-ui)) — the Next.js web portal users interact with
- **User toolkit API** ([toolbox-api](https://github.com/DATAPACT/toolbox-api)) — the Go REST backend that stores data, enforces auth and powers scenarios and the AI assistant

Users can open partner tools in secure iframes, manage documentation and files, create multi-tool scenarios, and use an AI Scenario Assistant that recommends tools and workflow steps based on the official DataPACT tool and platform documentation.

Earlier portal releases mainly provided menu navigation and basic embedding. In this release, that foundation has been greatly extended: Keycloak SSO with JWT/JWKS validation and an iframe SSO token bridge, Traefik ingress as the single public entry point, MinIO-backed file management, settings with AES-256-GCM encryption of personal LLM API keys, a role-gated tool and platform documentation catalog, scenario create/run with Loki-correlated logs, and a hybrid RAG Scenario Assistant. Helm charts and CI/CD to Azure Kubernetes Service (AKS) make the stack straightforward to deploy and operate alongside the wider DataPACT toolbox.

The User toolkit centres on loose integration of independently developed tools: the UI and API share Keycloak, MongoDB and MinIO so callers get one sign-in, one catalog and one place to compose scenarios, while each partner tool remains an autonomous service.

The portal is available to try live at [https://dp.assistcloud.net](https://dp.assistcloud.net). The UI code is available [here](https://github.com/DATAPACT/toolbox-ui), and the API [here](https://github.com/DATAPACT/toolbox-api).

For more information please contact [ASSIST Software](https://assist-software.net/).

User documentation is available on the DataPACT portal at [https://dp.assistcloud.net/documentation](https://dp.assistcloud.net/documentation). More documentation can be found [here](https://github.com/DATAPACT/toolbox-ui/tree/main/docs).

**Acknowledgement: The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)**
