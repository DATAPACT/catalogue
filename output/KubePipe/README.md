<div class="tool-header">
  <h1>KubePipe</h1>
  <a href="https://www.uibk.ac.at/">
    <img src="./images/uibk.jpg" alt="UIBKLogo">
  </a>
</div>

## **General Description**
KubePipe 0.2.0 is a control plane for Kubeflow Pipelines and Argo Workflows. From one API and web UI, an operator can submit a pipeline, check a stored ODRL policy, wait for a data-owner consent decision, and keep the policy, consent, compliance, and energy record with that run. Version 0.2.0 is the DataPACT end-of-year-2 release. Source: <https://github.com/DATAPACT/Kubepipe>.

## **Related Compliance Aspects**
- Consent before execution, when `consent.enforce_on_execution` is enabled
- ODRL access decisions through the DATAPACT ODRL-Engine
- Structural GDPR control checks on workflow YAML. The score is name-based and is not a legal compliance certificate
- Optional PII scan and anonymization utilities
- Per-run energy and CO₂ records, labelled measured or estimated

## **Main Goal/Functionalities**
- One interface for Kubeflow Pipelines and Argo Workflows
- A new consent request for each submission, with approve, reject, and revoke handling in Consent-Manager
- ODRL evaluation before submit, and a state-of-the-world check after the run
- Workflow admission checks and consent/policy gates injected into Argo workflows
- Run catalog with stored JSON evidence
- CarbonTracker measurements for local training when hardware counters are available; otherwise a labelled cluster estimate
- Optional MLflow and OpenTelemetry pilots
- React web UI

## **Architecture**
The picture below shows the component in the DATAPACT architecture.
![KubePipe Architecture](./images/architecture.png)

The running system is a React UI, a FastAPI service, and adapters for Kubeflow Pipelines and Argo. Consent-Manager and the ODRL-Engine stay separate services. KubePipe calls them; it does not replace them.

## **Component Definition**
KubePipe sits in front of Kubeflow Pipelines (v2 client) and Argo Workflows. It checks identity, workflow safety, the selected ODRL policy, and the consent request for that submission before it contacts the cluster. Approval in Consent-Manager releases the queued submission. The API then stores pre-run and post-run evidence next to the run. Cluster energy is an estimate unless CarbonTracker or Kepler supplies a measurement.

## **Screenshots**
![KubePipe Dashboard](./images/dashboard.png)

## **Commercial Information**

| Organisation(s) | License Nature | License |
|------------------|----------------|---------|
| University of Innsbruck | Not yet selected | Not yet selected |

## **Expected KPIs**

| What (Types) | How (Process) | Values |
|---|---|---|
| Unified submit path for KFP and Argo with consent and ODRL checks | With enforcement on, a run stays queued until the bound consent request is approved and the policy decision allows it | Version 0.2.0. API at http://127.0.0.1:8001. Compliance score is structural. Energy is per-run kWh and kg CO₂, labelled estimated or measured. |

## **Related Project Links**

| Project Links |
|---|
| Software GitHub Repository --> KubePipe <https://github.com/DATAPACT/Kubepipe> |
| DATAPACT Consent-Manager and ODRL-Engine are separate services started from `integration/start.sh` in this repository. Their source is not part of the KubePipe package. |
| DataPACT project <https://cordis.europa.eu/project/id/101189771> |

## **How To Install**

### Prerequisites
- Python 3.10+ with [uv](https://github.com/astral-sh/uv)
- Node.js 18+ for the web UI
- Docker and kubectl
- A local Kubernetes runtime: Minikube, kind, k3d, k3s, or Docker Desktop. An existing kubeconfig also works. `start_all.sh` installs Kubeflow Pipelines and Argo only on a local cluster when those namespaces are missing. It does not install them on a remote cluster.
- On Windows, Git Bash or WSL

### Detailed Steps

```bash
git clone https://github.com/DATAPACT/Kubepipe.git
cd Kubepipe
bash scripts/start_all.sh
```

On Windows:

```powershell
powershell -File scripts/start_all.ps1
```

`start_all.sh` starts the API and UI. On a local cluster it installs Kubeflow Pipelines and Argo Workflows when those namespaces are missing, copies Kubeflow MinIO artifact credentials into the Argo namespace, and installs metrics-server. When Docker is available it starts Keycloak if that container is not already present.

Stop the API, UI, KubePipe port-forwards, and Keycloak. A local Minikube, kind, k3d, or k3s cluster is stopped as well. Docker Desktop Kubernetes is left running.

```bash
bash scripts/stop_all.sh
# leave the cluster up:
STOP_CLUSTER=false bash scripts/stop_all.sh
```

| Service | URL |
|---------|-----|
| Backend API | http://127.0.0.1:8001 |
| Web UI | http://localhost:3000 |
| Kubeflow Pipelines | http://127.0.0.1:8080 |
| Argo Server | https://localhost:2746 |
| MinIO | http://127.0.0.1:9000 |
| Keycloak | http://localhost:8085 |

Version 0.2.0 is reported by `GET /api/v1/health/live`.

For a cluster install, `deploy/kubernetes/kubepipe.yaml` is a starting manifest. Replace every `REPLACE_ME` value and create the `kubepipe-env` Secret before applying it. That manifest is not a turnkey production install.

Consent-Manager and the ODRL-Engine are not started by `start_all.sh`. Start them with `integration/start.sh`, then set:

- `DATAPACT_POLICY_URL` to the ODRL-Engine base URL. No token is required. The engine must expose `POST /evaluate_access_request` and `POST /evaluate_policy_on_sotw`.
- `DATAPACT_CONSENT_URL` and `DATAPACT_CONSENT_TOKEN` for Consent-Manager. In production, the API token is required. A URL alone does not approve consent.

## **How To Use**

Open http://localhost:3000. Upload a workflow YAML, submit a run, and approve the new consent request in Consent-Manager. KubePipe then submits that queued run. A denied policy does not reach the cluster.

### Argo Workflows

```bash
kubepipe argo-deploy examples/argo/hello-world.yaml
kubepipe argo-status <workflow-name>
kubepipe argo-list
kubepipe argo-delete <workflow-name>
```

### Kubeflow Pipelines

```bash
curl -X POST http://127.0.0.1:8001/api/v1/execute \
  -H 'Content-Type: application/json' \
  -d '{"pipeline_id":"demo","environment":"dev","parameters":{}}'
```

`start_all.sh` forwards Kubeflow to `http://127.0.0.1:8080`.

### Argo → Kubeflow Conversion

```bash
uv run python demo_converter.py
```

Conversion covers a restricted direct-container subset. It does not claim full semantic equivalence for every Argo feature.

### Configuration

```yaml
# kubepipe.yaml
execution:
  mode: "mock"  # mock | kfp
  kfp_host: "http://127.0.0.1:8080"

consent:
  enforce_on_execution: true
```

## **Other Information**

### Documentation
- [User documentation](User%20documentation.md)
- [2nd year technical release](2nd%20Year%20Technical%20Release.md)
- [2nd year release summary](2nd%20Year%20Release%20Summary.md)
- [UI guide](UI_GUIDE.md)
- [Consent and policy walkthrough](CONSENT_AND_POLICY_WALKTHROUGH.md)
- [Troubleshooting](TROUBLESHOOTING.md)

### Contact
**University of Innsbruck**
- rajashekar.kolichala@uibk.ac.at
- radu.prodan@uibk.ac.at

### Acknowledgments
The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).

## **OpenAPI Specification**

Interactive API docs: http://127.0.0.1:8001/docs

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/health/live` | GET | Liveness, includes version |
| `/api/v1/execute` | POST | Execute a KFP pipeline |
| `/api/v1/runs/{id}` | GET | Get run status |
| `/api/v1/argo/deploy` | POST | Deploy an Argo workflow |
| `/api/v1/argo/workflows` | GET | List workflows |
| `/api/v1/workflows/validate` | POST | Validate workflow YAML |
| `/api/v1/workflows/compliance-check` | POST | Structural GDPR check |
| `/api/v1/workflows/estimate` | POST | Estimate workflow resources |

## **Additional Links**

n/a
