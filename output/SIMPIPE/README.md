<div class="tool-header">
  <h1>SIM-PIPE</h1>
  <a href="https://www.sintef.no/">
    <img src="./images/sim-pipe_logo.png" alt="SIM-PIPE logo" width="300">
  </a>
</div>

## **General Description**

SIM-PIPE is a sandbox for testing data pipelines before they go to production. Users upload a pipeline made of software containers, run it on sample input and get per-step metrics for CPU, memory, network, run time and estimated energy use. The results show which steps are bottlenecks and what resources the full pipeline will need.

Version [0.6.0](https://github.com/DataCloud-project/SIM-PIPE/tree/0.6.0) is the DataPACT end-of-year 2 release. It adds three things to the dry-run workflow. SIM-PIPE can run a pipeline step on an emulated node, a virtual machine with a chosen operating system, CPU count and memory size. It can send the input or output of a step to the DataPACT Moose service, which finds personal data in the text and returns a state-of-the-world (SotW) report that policy tools can check against ODRL policies. It can also import a pipeline from the DataPACT inLUMEN tool when a project is created.

Source code: <https://github.com/DataCloud-project/SIM-PIPE>

## **Related Compliance aspects**

- Personal data detection in pipeline step inputs and outputs through the Moose named entity recognition (NER) API, using the Data Privacy Vocabulary (DPV) schema
- A SotW report in CSV form for each analysed file, with ODRL columns (date and time, party, action, asset, contained data category, purpose) for policy compliance checks
- Per-step energy and carbon estimates through Carbontracker
- Dry runs execute in isolated containers. A gVisor runtime class can sandbox them further on clusters that support it

## **Main Goal/Functionalities**

- Run each step of a container-based pipeline in a sandbox with sample input
- Record metrics for every step and show them in the web interface to find bottlenecks
- Estimate the resources a pipeline needs by calculating step performance per resource used
- Create emulated nodes (virtual machines with Ubuntu 18.04 to 24.04, chosen CPU count and memory) and run dry runs on them to test a pipeline on different hardware profiles
- Analyse step inputs and outputs for personal data with Moose, store the report next to the file and download the SotW CSV
- Import a pipeline version from inLUMEN when creating a project, then review and edit the workflow before saving
- Manage the Moose, OpenRouter and inLUMEN API keys from the web interface
- Optional Keycloak login, set in the Helm values, with each user's projects and data kept apart
- Run on a laptop (Debian, Ubuntu, macOS or Windows through WSL2) or on any Kubernetes cluster through a Helm chart

## **Architecture**

![SIM-PIPE architecture](./images/sim-pipe_architecture.png)

SIM-PIPE is built from these components:

- **Controller.** A Node.js service with a GraphQL API that coordinates dry runs, projects, emulated nodes and metric retrieval. Each user's data is kept apart with Kubernetes labels.
- **Web interface.** A SvelteKit application at <http://localhost:8088> for creating projects, running and monitoring dry runs, browsing artifacts and inspecting metrics.
- **Argo Workflows.** Schedules and runs the containerised pipeline steps. Pipelines are Argo Workflow YAML files with DAG-based ordering, parameters and artifact passing between steps.
- **Kubernetes.** Every pipeline step runs as a pod. K3s is the recommended distribution for local and single-node installs, and any standard Kubernetes distribution works.
- **MinIO.** S3-compatible storage for pipeline inputs, outputs, intermediate data and reports.
- **Prometheus and cAdvisor.** cAdvisor samples CPU, memory, network and filesystem use of each container at high frequency, and Prometheus stores the time series.
- **Carbontracker.** A FastAPI service that estimates the energy use and carbon footprint of each step.
- **PostgreSQL.** Holds the archive of completed Argo runs.
- **Emulated nodes.** QEMU or WSL2 virtual machines that join the cluster as k3s nodes. The feature can be turned off with `controller.virtualization.enabled`.
- **Keycloak (optional).** OIDC authentication. When it is enabled, users log in through Keycloak and their data is kept apart by their Keycloak user ID. It is off in the default installation.

The architecture diagram and [ARCHITECTURE.md](https://github.com/DataCloud-project/SIM-PIPE/blob/main/ARCHITECTURE.md) predate this release. They still show SFTPGo, which 0.6.0 removed, and do not show emulated nodes, Moose or inLUMEN.

## **Component Definition**

SIM-PIPE belongs to the PipelineR group of DataPACT tools and is the testing and profiling step before a pipeline is deployed. Pipeline steps written and configured with other DataPACT tools can be submitted to SIM-PIPE as Argo Workflow dry runs, where they run in a sandbox and are measured. The CPU, memory, network and carbon figures help decide how many resources to allocate and which steps to optimise before deployment to the target infrastructure. SIM-PIPE can import pipelines from inLUMEN, and it calls the Moose API for personal data detection. The SotW CSV it produces is meant as input for policy monitoring tools such as the DataPACT ODRL-Engine, which checks a CSV state of the world against an ODRL policy. This lets a policy be checked against what a pipeline step actually produced.

## **Screenshots**

![Dry run results in the SIM-PIPE web interface](./images/dry-run-results.png)

The dry run page shows the pipeline graph and, for each step, the run time, CO₂ and energy estimates, status, input and output files. The Data Analysis column starts the personal data analysis of an input or output file.

## **Commercial Information**

| Organisation (s) | License Nature | License |
| --- | --- | --- |
| SINTEF | Open Source | Apache License 2.0 |

## **Expected KPIs**

| What (types) | How (Process) | Values |
| --- | --- | --- |
| Data/AI pipelines profiling and compliance evaluation | Questionnaire about usability and ease of use: Brooke, J. (1996). SUS: A quick and dirty usability scale. Usability evaluation in industry, 189(194), 4-7 | A mean SUS score of at least 80 across 20 participants, with no more than 20% of individual scores below 70 |

Progress towards KPIs:

* 04/03/2026: Integrations with LionLinker were completed and new buttons were added to show the information collected by the data analysis. The new UI/UX features were demonstrated to users within the project. Assessment of the KPI is planned for the end of year 2, with a final assessment in year 3.
* 16/12/2026: Release 0.6.0 added emulated nodes, personal data analysis of step inputs and outputs with SotW export, pipeline import from inLUMEN and Keycloak login. The SUS assessment has not been carried out yet.

## **Related Project Links**

| Project Links |
| --- |
| Software GitHub repository: <https://github.com/DataCloud-project/SIM-PIPE> |
| Release tag 0.6.0: <https://github.com/DataCloud-project/SIM-PIPE/tree/0.6.0> |
| Releases: <https://github.com/DataCloud-project/SIM-PIPE/releases> |
| Controller (GraphQL API, emulated nodes, Moose and inLUMEN integrations): <https://github.com/DataCloud-project/SIM-PIPE/tree/main/controller> |
| Web interface: <https://github.com/DataCloud-project/SIM-PIPE/tree/main/frontend> |
| Helm chart source: <https://github.com/DataCloud-project/SIM-PIPE/tree/main/charts/simpipe> |
| Example pipelines: <https://github.com/DataCloud-project/SIM-PIPE/tree/main/examples> |
| Helm chart: `oci://ghcr.io/datacloud-project/simpipe` (version 0.6.0) |
| Changelog: <https://github.com/DataCloud-project/SIM-PIPE/blob/main/CHANGELOG.md> |
| Moose API documentation: <https://moose.zooverse.dev/docs> |
| DataPACT project: <https://cordis.europa.eu/project/id/101189771> |

## **How To Install**

### Requirements

- Debian or Ubuntu, or macOS with [Homebrew](https://brew.sh/) (the install script uses Colima). Windows users can install through WSL2 with a Debian-based distribution
- Python 3
- For a cluster install: Kubernetes and Helm. SIM-PIPE is developed on k3s
- On Linux, your own Docker installation if you want to build container images locally. The install script sets up k3s with containerd and does not install Docker
- Optional: a Moose API key and an OpenRouter API key for personal data analysis
- Optional: an inLUMEN instance, its client secret and an LLM API key for pipeline import
- Optional: a Linux host with hardware KVM (`/dev/kvm`) and `/dev/net/tun`, or WSL2 on Windows, for emulated nodes

### Detailed steps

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

## **How To Use**

While `forwarding.py` runs, open <http://localhost:8088/> in a browser.

1. Create a project for your pipeline. Upload an Argo Workflow template or import one from inLUMEN.
2. Start a dry run with sample input. Pick an emulated node if you want the run on a specific hardware profile.
3. Open the dry run to see the pipeline graph, logs, metrics per step and energy estimates.
4. In the Data Analysis column, select an input or output file of a step to run the Moose analysis and see detected personal data. The report is stored next to the file and the SotW CSV can be downloaded.

From the command line you can run the hello-world example. On macOS with Colima, a Docker build is enough:

```bash
docker buildx build -t hello-world examples/hello-world
argo submit --watch examples/hello-world/hello-world.yaml
argo logs @latest
```

On Linux, k3s uses containerd, so import the image after building it:

```bash
docker buildx build -t hello-world:latest examples/hello-world
docker save hello-world:latest | sudo k3s ctr images import -
```

The full guide is in the [User documentation](<User documentation.md>).

## **Other Information**

### Documentation

- [User documentation](<User documentation.md>)
- [2nd Year Technical Release](<2nd Year Technical Release.md>)
- [2nd Year Release Summary](<2nd Year Release Summary.md>)
- [Architecture](https://github.com/DataCloud-project/SIM-PIPE/blob/main/ARCHITECTURE.md)

### Security

The default installation is not secure. It is meant for a single trusted user on a local machine and has authentication turned off. Before you expose SIM-PIPE on a network, enable Keycloak authentication (set `controller.keycloak.oauth2IssuerEndpoint` and the `frontend.keycloak` block in the Helm values) and change the default credentials. The port forwards bind to localhost by default.

### Verification status

The Moose analysis, the inLUMEN import and Keycloak login were tested by the development team. The install scripts, the Helm chart, the hello-world example and the web interface were tested with the 0.6.0 release on macOS (Apple silicon) with Colima. The Debian/Ubuntu install, emulated nodes and the upgrade from 0.5.1 were not tested as part of the release.

### Contact

Nikolay Nikolov, SINTEF Digital ([nvnikolov](https://github.com/nvnikolov) on GitHub). Report issues at <https://github.com/DataCloud-project/SIM-PIPE/issues>.

### Acknowledgments

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).

## **OpenAPI Specification**

n/a. SIM-PIPE exposes a GraphQL API. The schema is in [controller/src/server/schema.graphql](https://github.com/DataCloud-project/SIM-PIPE/blob/main/controller/src/server/schema.graphql).

## **Additional Links**

n/a
