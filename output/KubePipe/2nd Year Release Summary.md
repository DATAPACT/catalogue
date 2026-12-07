## KubePipe now holds a pipeline run until the data owner approves it

**KubePipe 0.2.0** is now available. It helps machine-learning operators and data owners to submit Kubeflow or Argo pipelines without losing track of who allowed the data use.

In this release, a new run waits until the matching consent request is approved, and the policy check is stored with the run. The update also records energy and compliance notes beside that same run, so a later review does not depend on a separate spreadsheet. KubePipe is designed for teams that already run pipelines on Kubernetes and need a single place to submit, wait, and look back.

The KubePipe team at the University of Innsbruck: a run should not reach the cluster until the consent for that submission and the policy decision are both visible.

The tool is available to deploy from https://github.com/DATAPACT/Kubepipe. Clone the repository and run `bash scripts/start_all.sh`, then open http://localhost:3000. Questions: rajashekar.kolichala@uibk.ac.at.

**Watch:** N/A

More information: https://github.com/DATAPACT/Kubepipe/blob/main/docs/User%20documentation.md

**Acknowledgement: The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
