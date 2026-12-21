### SIM-PIPE 0.6.0

- Release date: 2026-12-16
- Repository: https://github.com/DataCloud-project/SIM-PIPE
- Release/tag: https://github.com/DataCloud-project/SIM-PIPE/releases/tag/0.6.0
- Release owner/contact: Nikolay Nikolov, SINTEF Digital, https://github.com/DataCloud-project/SIM-PIPE/issues
- Previous version: 0.5.1
- Status: beta

### Summary

SIM-PIPE lets pipeline developers run a container-based data pipeline on sample input and measure each step before deployment. This release adds emulated nodes, so a dry run can execute on a virtual machine with a chosen operating system, CPU count and memory. It adds personal data analysis of step inputs and outputs through the DataPACT Moose service, with a state-of-the-world (SotW) CSV that policy tools can check against ODRL policies. It also adds pipeline import from the DataPACT inLUMEN tool and Keycloak login that is set up in the Helm values. Pipeline developers can test hardware profiles without extra machines and start from a pipeline designed in inLUMEN. Data owners can see what personal data a pipeline step reads and produces.

### Tool update

New:

- Emulated nodes. A new VMs page creates, shuts down and deletes virtual machines (Ubuntu 18.04 to 24.04) that join the cluster as k3s nodes. QEMU is used on Linux hosts with KVM and WSL2 on Windows. The controller sets up the network bridge on first use. The chart adds a `VMNode` custom resource definition and a cluster role for the controller. The feature is switched with `controller.virtualization.enabled`.
- Node selection for dry runs. When emulated nodes are running, the dry run form lets you pick the node to run on.
- Moose integration. The controller sends the text of a step's input or output file to the Moose NER API with the DPV schema, shows the detected entities and stores the report next to the file.
- SotW export. Each saved Moose report also produces a CSV with ODRL columns (date and time, party, action, asset, contained data category, purpose), which can be downloaded in the web interface.
- inLUMEN integration. The project form can fetch pipeline versions from an inLUMEN instance and import the Argo Workflow that inLUMEN generates. SIM-PIPE authenticates to inLUMEN with a Keycloak client credentials grant.
- Two-step project form. The workflow template can be reviewed and edited before the project is created.
- API tokens page for the Moose, OpenRouter and inLUMEN LLM keys and the k3s cluster secret.
- `secrets_manager.py` asks for the optional API keys during the Linux install and creates the Kubernetes secrets.

Changed:

- Keycloak login is configured in the Helm values. Setting `controller.keycloak.oauth2IssuerEndpoint` turns on token checks in the controller and the login screen in the frontend. Leaving it empty runs without login.
- MinIO and PostgreSQL are deployed from templates in the SIM-PIPE chart instead of the Bitnami subcharts. PostgreSQL uses the official `postgres` image. MinIO uses the community-maintained `pgsty/minio` and `pgsty/mc` images, because the `minio/minio` images are no longer published.
- The Linux install script installs k3s with its bundled containerd and no longer installs Docker. The scripts do not add the user to the `docker` group, and `install.py` asks before it changes kubeconfig permissions.
- The install script accepts Helm 4.
- Carbontracker results load in the background and are cached, so the metrics page loads faster.
- The Helm chart is published as `oci://ghcr.io/datacloud-project/simpipe`. Earlier documentation used the wrong name `sim-pipe`.
- Frontend refactoring and ESLint fixes in the controller and frontend.

Removed:

- SFTPGo is no longer part of the chart.
- The old top-level `emulation/` scripts. They moved into the controller image.

Change sets: [PR #192](https://github.com/DataCloud-project/SIM-PIPE/pull/192), [PR #193](https://github.com/DataCloud-project/SIM-PIPE/pull/193) and [PR #194](https://github.com/DataCloud-project/SIM-PIPE/pull/194). The full list is in the [CHANGELOG](https://github.com/DataCloud-project/SIM-PIPE/blob/main/CHANGELOG.md).

### Requirements and compatibility

- Supported platforms/runtimes: Debian and Ubuntu with k3s, macOS with Colima, Windows through WSL2 with a Debian-based distribution, and any Kubernetes cluster through Helm. Emulated nodes need a Linux host with hardware KVM (`/dev/kvm`) and `/dev/net/tun`, or Windows with WSL2. The install scripts and the chart were tested on macOS (Apple silicon) with Colima 0.10.3, Helm 4.3.3, kubectl 1.37.4 and Argo CLI 4.1.7.
- Dependencies/integrations: Argo Workflows (chart 0.32.2), Argo Events (chart 2.4.0), kube-prometheus-stack (chart 48.3.1), cAdvisor with the SIM-PIPE cAdvisor bridge 0.3.0, MinIO (`pgsty/minio` RELEASE.2026-08-04T00-00-00Z), PostgreSQL 15.4, Docker registry (chart 2.2.2) and Carbontracker. Optional: Keycloak for authentication, the Moose API (https://moose.zooverse.dev/docs) with OpenRouter for personal data analysis, and inLUMEN with an LLM provider for pipeline import.
- Compatibility with previous versions: The GraphQL API gained queries and mutations for emulated nodes, Moose, inLUMEN and API tokens. Compatibility of existing API clients was not tested. The chart no longer deploys SFTPGo, so file access over SFTP, FTP or WebDAV is gone.
- Known limitations:
  - Verification: the Moose analysis, the inLUMEN import and Keycloak login were tested by the development team. Not verified in this release: the Debian/Ubuntu install, emulated nodes, the upgrade from 0.5.1 and Helm 3.
  - Emulated nodes do not work on macOS.
  - The SotW CSV uses fixed values for party, action, asset and purpose.
  - Authentication is off in the default installation.
  - The default `controller.inlumen.endpoint` points to a development server and must be changed or turned off.
  - `start.py` prints "simpipe is ready" even when the Helm install fails.
  - Upgrades through `start.py` skip Helm hooks, so the MinIO bucket setup job only runs on a first install.

### Upgrade and migration

Starting version: 0.5.x. The upgrade was not tested. A fresh install of 0.6.0 is the verified path.

What changes for existing installations:

- MinIO and PostgreSQL moved from Bitnami subcharts to templates in the SIM-PIPE chart, and MinIO runs a different image. It is not verified that existing volumes are reused or that the new MinIO image reads data written by the old one. Download the artifacts you need from the MinIO buckets (`artifacts`, `logs`, `registry`) before you upgrade.
- SFTPGo is removed.
- The chart address is `oci://ghcr.io/datacloud-project/simpipe`.
- New optional secrets exist for Moose, OpenRouter and inLUMEN.

Steps with the scripts:

```bash
git fetch --tags
git checkout 0.6.0
python3 start.py
```

or, on an existing cluster:

```bash
helm upgrade simpipe oci://ghcr.io/datacloud-project/simpipe --version 0.6.0 -f charts/simpipe/values.yaml
```

To roll back, reinstall chart 0.5.1 and restore the saved data.

### Installation and deployment

The install scripts support Debian/Ubuntu (k3s) and macOS (Colima). For other distributions, use the Helm install below.

```bash
git clone --branch 0.6.0 https://github.com/DataCloud-project/SIM-PIPE.git
cd SIM-PIPE
python3 install.py
python3 start.py
```

`install.py` installs the missing tools. On Debian/Ubuntu it installs Ansible, then k3s with its bundled containerd, Helm, the Argo CLI and socat. It then asks for the optional Moose and OpenRouter API keys and installs the Helm chart with `charts/simpipe/values.yaml`. Leave the keys blank to skip them and add them later in the web interface. On macOS it installs kubectl, Colima, Helm, the Argo CLI and Docker with Homebrew.

`start.py` runs `install.py`, starts Colima with Kubernetes on macOS, installs or upgrades the Helm chart and waits for the SIM-PIPE pods. On Linux it does not start k3s for you. On macOS the scripts do not ask for the API keys. Add them on the API tokens page.

Set `KUBECONFIG` to point to your cluster. The scripts fall back to `~/.kube/config` or `/etc/rancher/k3s/k3s.yaml` if they exist. If the k3s kubeconfig is not readable, `install.py` asks before it changes the file's permissions.

To reach the services from your machine, run:

```bash
python3 forwarding.py
```

**Install on an existing Kubernetes cluster.** Use a clean cluster if you can. Create the secrets you need first (see `secrets_manager.py` and the [secrets table](https://github.com/DataCloud-project/SIM-PIPE/blob/main/README.md#secrets-and-api-tokens)), then install the chart:

```bash
# Released chart
helm install simpipe oci://ghcr.io/datacloud-project/simpipe --version 0.6.0 -f charts/simpipe/values.yaml
# or the chart in the repository
helm install simpipe ./charts/simpipe -f charts/simpipe/values.yaml
```

Review these defaults in `charts/simpipe/values.yaml` before you install on a shared cluster:

- `controller.virtualization.enabled` is `true`. The controller then runs privileged with host mounts for `/dev/kvm`, `/dev/net/tun` and `/proc`. Set it to `false` if you do not need emulated nodes.
- `controller.keycloak.oauth2IssuerEndpoint` is empty, which turns authentication off.
- `controller.inlumen.endpoint` points to a development server. Set it to your own inLUMEN instance, or clear `controller.inlumen.clientId` to turn the integration off.
- MinIO is enabled with default credentials.
- Carbontracker, the cAdvisor bridge and Argo Workflows are enabled.

### Security, privacy, and data handling

- Pipeline inputs, outputs, logs and metrics are stored in the cluster where SIM-PIPE runs (MinIO, PostgreSQL and Prometheus).
- When a user starts a Moose analysis, the text of the selected input or output file is sent to the Moose API and to the LLM provider configured for it (OpenRouter by default). The returned report and SotW CSV are stored in MinIO next to the file. Operators must make sure that data sent for analysis may be shared with these services.
- When a user imports a pipeline from inLUMEN, SIM-PIPE calls the configured inLUMEN endpoint and passes the LLM settings and API key that inLUMEN uses to generate the workflow. The default endpoint in the chart is a development server. Operators must set their own endpoint or turn the integration off.
- The Moose, OpenRouter and inLUMEN keys and the k3s cluster token are stored as Kubernetes secrets and can be updated in the web interface.
- With `controller.virtualization.enabled` (the default), the controller runs privileged with host mounts for `/dev/kvm`, `/dev/net/tun` and `/proc` so it can create emulated nodes and configure their network bridge. With it disabled, the controller runs without privileges or host access.
- Authentication is off by default and MinIO uses default credentials. The default installation is meant for a single trusted user on a local machine. With Keycloak enabled, the controller checks a token on every GraphQL request and keeps each user's data apart by their Keycloak user ID. Operators must enable authentication and change the default credentials before exposing SIM-PIPE on a network.

### Documentation

- Tool description: [docs/README.md](README.md)
- User guide: [User documentation](<User documentation.md>)
- API/technical reference: GraphQL schema at https://github.com/DataCloud-project/SIM-PIPE/blob/0.6.0/controller/src/server/schema.graphql and architecture at https://github.com/DataCloud-project/SIM-PIPE/blob/0.6.0/ARCHITECTURE.md

### Demo and media (if available)

- Demo video: N/A

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
