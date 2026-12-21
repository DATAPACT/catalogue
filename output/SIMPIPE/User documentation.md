# SIM-PIPE user documentation

This guide covers SIM-PIPE 0.6.0. Installation is described in the [catalogue entry](README.md#how-to-install). The upstream [README](https://github.com/DataCloud-project/SIM-PIPE/blob/main/README.md) and [ARCHITECTURE.md](https://github.com/DataCloud-project/SIM-PIPE/blob/main/ARCHITECTURE.md) have more background.

## Purpose of the tool

SIM-PIPE is a testing and profiling platform for data pipelines. It runs pipeline steps in a sandbox with sample input, collects hardware and performance metrics and performs dry runs of the full pipeline to find bottlenecks and resource needs before a production deployment.

## Use in DataPACT

In DataPACT, SIM-PIPE is the testing and profiling step before an Argo Workflows pipeline is deployed. Pipelines written with other DataPACT tools, for example inLUMEN, can be submitted to SIM-PIPE as dry runs, where they run in a sandbox and are measured. The CPU, memory, network and carbon figures help decide how many resources to allocate and which steps to optimise. The Moose analysis adds a check for personal data in the inputs and outputs, and its state-of-the-world report can be passed to DataPACT policy tools.

The components SIM-PIPE is built from are listed in the [catalogue entry](README.md#architecture).

## Concepts

- **Project.** One pipeline. A project holds the pipeline definition and all dry runs of it.
- **Pipeline definition.** An [Argo Workflow](https://argoproj.github.io/workflows/) template in YAML. Each step is a software container.
- **Dry run.** One execution of the pipeline on sample input. SIM-PIPE records logs, metrics and outputs for every step.
- **Artifact.** An input or output file of a step, stored in the MinIO object store.
- **Emulated node.** A virtual machine that joins the cluster as an extra Kubernetes node. You choose its operating system, CPU count and memory, and can run a dry run on it.

## Open the web interface

Start SIM-PIPE with `python3 start.py`, then run `python3 forwarding.py` in a separate terminal and keep it running. Open <http://localhost:8088/>.

The menu on the left has these pages:

| Page | What it is for |
| --- | --- |
| Projects | Create projects, start dry runs and view results |
| Artifacts | Browse the files stored in MinIO |
| Registry | Store credentials for private container registries |
| API tokens | Set the Moose, OpenRouter and inLUMEN LLM API keys and the k3s cluster secret |
| VMs | Create and manage emulated nodes |

## Prepare a pipeline

Build a container image for each step. On macOS with Colima, Kubernetes uses the Docker runtime, so an image you build with Docker can be used directly:

```bash
docker buildx build -t hello-world examples/hello-world
```

On Linux, k3s uses containerd and the install script does not install Docker. Build the image with your own Docker installation and import it into k3s:

```bash
docker buildx build -t hello-world:latest examples/hello-world
docker save hello-world:latest | sudo k3s ctr images import -
```

Images from a private registry need credentials. Add them on the **Registry** page.

Write the pipeline as an Argo Workflow template. The [examples folder](https://github.com/DataCloud-project/SIM-PIPE/tree/main/examples) has templates to start from, including `hello-world`, `fake-file-process`, `remote-patient-monitoring` and the NHRF pipelines.

## Create a project

1. Open **Projects** and choose to create a new project.
2. Enter a project name.
3. Choose the template source:
   - **Upload file** to upload an Argo Workflow template in YAML or JSON.
   - **Import from inLUMEN** to fetch the pipeline versions from inLUMEN and select one (see [Import a pipeline from inLUMEN](#import-a-pipeline-from-inlumen)).
4. Choose **Next**. Review the workflow template and edit it if needed.
5. Create the project.

## Run a dry run

1. Open the project and choose to start a new dry run.
2. If emulated nodes are running, select the node to run on. Otherwise the dry run uses the default cluster nodes.
3. For each step, upload the input files and set any environment parameters.
4. Submit.

The dry run page shows the pipeline graph and a table with the status of each step.

![Dry run results](./images/dry-run-results.png)

When a step finishes you can open it to see:

- its logs
- CPU, memory and network use over time
- run time and input and output file sizes
- energy (kWh) and CO₂ estimates from Carbontracker, per step and in total
- links to its output artifacts

Compare dry runs of the same project to see how a change in the code, the input size or the node affects performance.

## Check inputs and outputs for personal data

SIM-PIPE can send the text of a step's input or output file to the Moose named entity recognition service, which finds personal data using the Data Privacy Vocabulary (DPV). This needs a Moose API key and an OpenRouter API key (see [API keys](#api-keys)).

1. Open a finished dry run. The table lists each step with its input and output artifacts.
2. In the **Data Analysis** column, select one of the step's input or output artifacts to start the Moose analysis.
3. SIM-PIPE shows the detected entities with their DPV type and confidence.

The first analysis of an artifact is saved next to it. SIM-PIPE also writes a state-of-the-world (SotW) CSV with one row per detected entity, which you can download from the analysis view. The columns are ODRL date and time, party, action, asset, contained data category and purpose. You can pass this file to a policy tool such as the DataPACT ODRL-Engine to check it against an ODRL policy. Running the analysis again shows a new result without replacing the saved report until you choose to save it.

The file's text is sent to the Moose service and to the LLM provider configured for it (OpenRouter by default). Do not analyse data you are not allowed to share with these services.

## Import a pipeline from inLUMEN

inLUMEN is the DataPACT tool for designing pipelines. SIM-PIPE can fetch the pipeline versions stored in an inLUMEN instance, and inLUMEN generates the Argo Workflow for the selected version with an LLM. The operator sets this up once:

- Set `controller.inlumen.endpoint` in the Helm values to your inLUMEN instance. The default points to a development server.
- Create the `simpipe-inlumen` secret with the inLUMEN client secret. SIM-PIPE uses it to get a Keycloak token for calls to inLUMEN.
- Set the inLUMEN LLM API key on the **API tokens** page.

Then choose **Import from inLUMEN** when you create a project, fetch the versions and select one.

## Emulated nodes

Emulated nodes let you test a pipeline on a hardware profile different from your machine. They need a Linux host with hardware KVM (`/dev/kvm`) and `/dev/net/tun`, where they run as QEMU virtual machines, or Windows with WSL2. They do not work on macOS. SIM-PIPE detects the host and sets up the network bridge the first time you create a node.

The feature is on by default (`controller.virtualization.enabled` in the Helm values). Turn it off if you do not need it, because it makes the controller run privileged.

Before you create a node, check the k3s cluster token and the server IP on the **API tokens** page. The Linux install script tries to fill them in. The new node uses them to join the cluster.

1. Open **VMs** and choose **Create**.
2. Enter a name and select the operating system (Ubuntu 18.04, 20.04, 22.04 or 24.04).
3. Set the number of CPUs and the memory in MB.
4. Submit and wait until the node status is running.

Select a node in the list to **Shutdown** or **Delete** it. When you start a dry run, running nodes appear in the node selector.

## API keys

On Linux, the install script asks for the Moose and OpenRouter API keys and stores them as Kubernetes secrets. You can leave them blank during installation. On macOS the scripts do not ask. In both cases you can add or change the keys on the **API tokens** page, together with the inLUMEN LLM API key. Ask the Moose service operators for a Moose key. Get an OpenRouter key from <https://openrouter.ai/>.

The Moose API itself is documented at <https://moose.zooverse.dev/docs>. The upstream README lists the [Kubernetes secrets](https://github.com/DataCloud-project/SIM-PIPE/blob/main/README.md#secrets-and-api-tokens) behind each key.

## Command line use

SIM-PIPE runs standard Argo Workflows, so the `argo` command line tool works against it:

```bash
argo submit --watch examples/hello-world/hello-world.yaml
argo logs @latest
```

The controller has a GraphQL API that the web interface uses. Its schema is in [schema.graphql](https://github.com/DataCloud-project/SIM-PIPE/blob/main/controller/src/server/schema.graphql).

## Authentication

Authentication is off in the default installation, and every request runs as one local user. To give several users their own projects and data, enable Keycloak (OIDC) in `charts/simpipe/values.yaml`:

```yaml
controller:
  keycloak:
    # Leave empty to run without login.
    oauth2IssuerEndpoint: "https://keycloak.example.com/realms/myrealm"

frontend:
  keycloak:
    url: "https://keycloak.example.com"
    realm: "myrealm"
    clientId: "sim-pipe-web"
```

Apply the change with `helm upgrade --install simpipe ./charts/simpipe -f charts/simpipe/values.yaml`. Setting `oauth2IssuerEndpoint` turns on token checks in the controller and the login screen in the web interface. The controller pod must be able to reach the endpoint.

The realm needs two clients: a public client `sim-pipe-web` for browser login and a confidential client `sim-pipe` for scripts that call the API. The upstream README describes the [client settings and token claims](https://github.com/DataCloud-project/SIM-PIPE/blob/main/README.md#keycloak-authentication) and shows how to call the GraphQL API with a token.

Users then log in through Keycloak, and the controller keeps their data apart by labelling Kubernetes resources with their Keycloak user ID.

## Security notes

The default installation is meant for one trusted user on a local machine. It has default credentials for MinIO and authentication turned off. With emulated nodes enabled, the controller runs privileged with access to host devices. Do not expose SIM-PIPE to an untrusted network.

## Verification status

The Moose analysis, the inLUMEN import and Keycloak login were tested by the development team. The install scripts, the Helm chart, the hello-world example and the web interface were tested with the 0.6.0 release on macOS (Apple silicon) with Colima. The Debian/Ubuntu install, emulated nodes and the upgrade from 0.5.1 were not tested as part of the release.

## Troubleshooting

- **The web interface does not load.** Check that `forwarding.py` is still running and that all pods are ready with `kubectl get pods`.
- **The scripts cannot reach the cluster.** Set `KUBECONFIG` to your cluster configuration. On Linux, start k3s yourself if it is down.
- **Docker does not work under WSL2.** See [this WSL issue comment](https://github.com/microsoft/WSL/issues/6655#issuecomment-1142933322). The install script tries to apply the fix.
- **Moose analysis fails.** Check that both API keys are set on the **API tokens** page.
- **`start.py` says SIM-PIPE is ready but nothing runs.** The script prints this even when the Helm install failed. Check the Helm output above the message and run `helm list` and `kubectl get pods`.
- **No nodes in the dry run node selector.** Only running emulated nodes are listed. Check their status on the **VMs** page.

Report problems at <https://github.com/DataCloud-project/SIM-PIPE/issues>.
