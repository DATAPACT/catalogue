### KubePipe 0.2.0

- Release date: 2026-12-03
- Repository: https://github.com/DATAPACT/Kubepipe
- Release/tag: not tagged; version 0.2.0 is in `pyproject.toml` and `GET /api/v1/health/live` on branch `main`
- Release owner/contact: Rajashekar Kolichala and Radu Prodan, University of Innsbruck (rajashekar.kolichala@uibk.ac.at, radu.prodan@uibk.ac.at)
- Previous version: 0.1.0
- Status: beta

### Summary
Version 0.2.0 makes KubePipe usable as a consent- and policy-aware front door for Kubeflow Pipelines and Argo Workflows. Operators get one submit path, a consent request per submission, an ODRL decision, and a stored evidence record. Data scientists and compliance officers can see why a run waited, ran, or was denied.

### Tool update
- Each submission gets its own consent request, bound to the pipeline identity. A queued run is released only after that request is approved.
- ODRL evaluation runs before cluster submit. A missing stored policy denies the run when enforcement is on in production.
- Argo workflows receive in-cluster policy and consent checks. The injected placeholder cleanup step that always failed has been removed.
- Pending consent records are claimed with a lease so a retry does not create a second external run. The pending view is limited to admin and compliance roles and no longer returns workflow YAML.
- Owner emails for a run come from a trusted map. A data scientist cannot nominate themselves as the data owner.
- The UI defaults GDPR controls to on, sends KFP run parameters in a JSON body, and shows a queued consent state.
- Keycloak token checks verify the issuer and read roles only from the configured KubePipe clients.
- API, UI, and Kubernetes starting manifests are in the repository (`Dockerfile`, `ui/Dockerfile`, `deploy/kubernetes/kubepipe.yaml`).
- Automated tests cover the consent queue, policy identity, and API contracts. Live Consent-Manager tests stay off unless `KUBEPIPE_RUN_LIVE_TESTS=1`.

### Requirements and compatibility
- Supported platforms/runtimes: Linux for the tested developer path; Python 3.10+; Node.js 18+ for the UI; a local Kubernetes runtime (Minikube, kind, k3d, k3s, or Docker Desktop) for Kubeflow and Argo. Windows is supported through Git Bash or WSL for `start_all.ps1`.
- Dependencies/integrations: Kubeflow Pipelines v2 client (`kfp` 2.7.0) and Argo Workflows on the cluster; DATAPACT ODRL-Engine at `DATAPACT_POLICY_URL`; DATAPACT Consent-Manager at `DATAPACT_CONSENT_URL` with `DATAPACT_CONSENT_TOKEN` in production. Keycloak is optional for local development and expected in the cluster manifest. MLflow and OpenTelemetry are optional and off unless configured.
- Compatibility with previous versions: 0.2.0 keeps the same local URLs and `kubepipe.yaml` execution modes (`mock` or `kfp`). KFP create-run no longer accepts a GDPR opt-out query parameter. Policy identity uses the pipeline id, not a display name. A rejected deploy that used to return HTTP 200 now returns HTTP 400 with `"status": "rejected"`. A denied deploy returns HTTP 403.
- Known limitations: the GDPR score is structural and is not a legal determination. Cluster energy is estimated unless CarbonTracker or Kepler records a measurement. Argo-to-KFP conversion covers a restricted container subset. The consent queue is a file with a lock, so the shipped manifest runs one API replica. There is no published demo video.

### Upgrade and migration
From 0.1.0, pull the repository and restart with `scripts/start_all.sh`. No data migration is required. Set `DATAPACT_CONSENT_TOKEN` before using production mode. If you deploy with `deploy/kubernetes/kubepipe.yaml`, create the `kubepipe-env` Secret and replace every `REPLACE_ME` value first. Existing local JSON stores under `data/` are not part of the release.

### Installation and deployment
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

### Security, privacy, and data handling
KubePipe stores queued workflow YAML and run evidence on the API volume (`/app/data` and `/app/artifacts` in the cluster manifest). Consent decisions stay in Consent-Manager. Policy text sent for evaluation goes to the configured ODRL-Engine. Production mode refuses to start without Keycloak, does not write Consent-Manager's database, and does not accept an untrusted owner email from a data scientist. The pending-deploy API returns redacted metadata to admin and compliance roles only. Operators must supply secrets outside the manifest and must not treat the structural compliance score as a GDPR clearance.

### Documentation
- Tool description: [docs/README.md](README.md)
- User guide: [docs/User documentation.md](User%20documentation.md)
- API/technical reference: http://127.0.0.1:8001/docs when the API is running

### Demo and media (if available)
- Demo video: N/A

## Acknowledgements
The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
