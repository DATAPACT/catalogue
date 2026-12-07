# SemT-X framework

Powered by 

[<img src="./images/UNIMIB-logo.png" alt="UniMiB Logo" width="100"/>](https://www.unimib.it/)

| Project Links |
| ------------- | 	
| Software GitHub Repository --> SemT-X software <[https://github.com/I2Tunimib](https://github.com/I2Tunimib)> |
| Current release --> **v2.0.0** (end of year 2): [SemT-UI v2.0.0](https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0), [SemT-backend v2.0.0](https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0) |
| Release notes --> [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md), [2nd Year Release Summary](./2nd%20Year%20Release%20Summary.md) |
| User documentation --> [User documentation](./User%20documentation.md), [https://i2tunimib.github.io/I2T-docs/](https://i2tunimib.github.io/I2T-docs/) |

## **General Description**
SemT-X is a modular framework designed to support the semantic description, enrichment, alignment, and interoperability of tabular data. It also enables users to invoke compliance services to verify and validate data, and to receive guidance on enforcing any prescriptions required to ensure compliance.

SemT-X enriches datasets with machine-readable semantic annotations that help identify data categories, usage restrictions and interoperability requirements, which policy and compliance assessment tools can then use. The generated annotations and provenance information can also support dataset documentation, the identification of sensitive data categories and the traceability of data transformations.

> **Disclaimer:** Compliance support in SemT-X is a **demo implementation**. In the current release, only **GDPR** checks are available. They are LLM-assisted, may be incomplete or wrong, and must be reviewed by a qualified person. SemT-X does **not guarantee** compliance with the GDPR or any other regulation, and its output is not legal advice. Other regulations (e.g. DGA, Data Act, AI Act) are not covered.

SemT-X guides users in the design of enrichment pipelines and in verifying their compliance by supporting the discovery of available enrichment and compliance services, the testing of their capabilities, and their use within the specific domain of the data to be enriched. Once the design is completed, the resulting pipeline can be exported as Python scripts to ensure the replicability of the intended workflow. These Python scripts can be executed interactively as notebooks, run as batch tools, or used as a basis for generating cloud-based pipelines. The most suitable execution mode depends on user needs and on the volume of data to be processed; cloud-based pipelines are typically appropriate only when handling very large datasets.

Comprehensive documentation is available at:
https://i2tunimib.github.io/I2T-docs/


## **Architecture**
<p align="center">
  <img src="./images/SemT-X architecture.png" alt="SemT-X architecture" width="600"/>
  <br/>
  <em>SemT-X Architecture</em>
</p>

## **Component Definition**
The framework adopts a service-based architecture, making it easily extensible to address specific technical and business requirements. 

A central component of the **SemT-X** architecture is the **back-end (SemTX-backend)**, which serves both as an advanced gateway to data enrichment services (modification, reconciliation, and extension) and as a manager of the datasets and tables involved (including model definition and storage of enriched data).

Access to the backend is provided through a **Web API**, which is used by a graphical front-end (**SemT-UI**) implemented as a web application, and by a **Python library (**SemT-Py**)** that enables programmatic access — for example, from a Jupyter Notebook.

**SemT-X** is designed so that new external services can be easily integrated by developers, following the framework’s structure and conventions.

### Service Structure

Each service within the framework is organized into three main components:

```jsx title="Service structure"
📦serviceId
 ┣ 📜index.js
 ┣ 📜requestTransformer.js
 ┗ 📜responseTransformer.js
```
The _index.js_ file defines the main properties and configuration parameters of the service to be integrated.
The _requestTransformer.js_ component is responsible for adapting the data received from the front-end to the format required by the target service API.
Conversely, the _responseTransformer.js_ component performs the reverse operation, ensuring that the data returned by the external service is converted into the structure expected by the front-end.

Comprehensive documentation describing the implementation details and integration procedures is available at:
https://i2tunimib.github.io/I2T-docs/

## **Screenshots**
SemT-X features are accessible interactively via a graphical user interface (SemT-UI) running in the browser, and programmatically via a Python library (SemT-Py).

<p align="center">
  <img src="images/SemT-UI.png" alt="Graphical User Interface — SemT-UI" width="600"/>
  <br/>
  <em>Graphical User Interface — SemT-UI</em>
</p>

<p align="center">
  <img src="images/SemT-Py.png" alt="Jupyter Notebook using the Python library — SemT-Py" width="400"/>
  <br/>
  <em>Jupyter Notebook using the Python library — SemT-Py</em>
</p>

## **Commercial Information**

| Organisation (s) | License Nature | License    |
| ---------------  | -------------- | ---------- |
| University of Milan-Bicocca           | Open Source    | Apache 2.0 |

## **Expected KPIs**

|What (types)|How(Process)|Values|
|------------|------------|------|
|Usability: ease of learning and overall user satisfaction when using the tool|	Assessment via the User Experience Questionnaire (UEQ)|Exceed the standard evaluation thresholds defined by the UEQ|


## **Top Features**
SemT-X delivers a comprehensive tool for the semantic enrichment of tabular data, combining automated processes with human expertise.

The main interface of the framework is the SemT-UI front-end, which provides:

- **Interactive Data Visualization**: Explore and visualize tabular data in an intuitive interface
- **Data Manipulation**: Access to modification services to make data compliant
- **Semantic Annotation**: Manually and automatically annotate data with semantic information
- **Human-in-the-Loop Workflows**: Guide users through refinement and validation processes
- **Integration Capabilities**: Seamless integration with knowledge bases and ontologies
- **Pipeline Design**: Discover, test, and validate enrichment processes
- **Pipeline Generation**: Export designed enrichment pipelines as Python scripts or Jupyter Notebook scripts

New in release v2.0.0:

- **New Services**: LLM-based modifier and LLM-based Wikidata reconciler, regular-expression modifier, in-place pseudonymisation, named-entity recognition text annotator, OpenStreetMap/OSRM routing, coordinate truncation, and an alternative mode of the Alligator reconciler
- **Compliance Verification (demo)**: Compliance checks are a new pluggable service category, so custom compliance services can be added in the same way as the other services. The included GDPR check is a demo: it is LLM-assisted, labels columns with Data Privacy Vocabulary (DPV) categories and suggests actions. Results are shown in column headers and can be exported. They are not guaranteed and must be reviewed
- **Pipeline Visualization and Editing**: The enrichment pipeline of a table is shown as a graph of operations and their dependencies. Users can redo a step, delete a step, restore an earlier state and recompute the steps that depend on it
- **Access Control**: Owner, editor and viewer roles for each dataset and each table; datasets are private by default
- **Concurrent Editing Protection**: Table locking, so that a second user opens a table in read-only mode while someone else is editing it
- **Schema Annotation and Reports**: Column types and properties (schema.org, QUDT units, XSD formats), exportable as JSON, HTML or Markdown reports
- **OpenAPI Documentation**: Swagger UI served by the backend

## **How To Install**
SemT-X installation requires the installation of SemT-UI and SemT-backend. SemT-Py, the Python library, is optional. Pipeline generation (export as Python scripts or notebooks) is built into SemT-backend.
Updated installation instructions are available at the respective repositories.

### Main Components
* [SemT-UI](https://github.com/I2Tunimib/I2T-frontend) - A web user interface for interactively accessing backend features  
* [SemT-backend](https://github.com/I2Tunimib/I2T-backend) - The core component, accessible via a REST API, manages and stores table descriptions and provides enrichment features through seamless, programmable access to external services
* [SemT-Py](https://github.com/I2Tunimib/I2T-library) - A Python library for programmatically accessing backend features  

### Requirements

Docker with Docker Compose, and Git. Node.js 20 (and Python 3 for the backend) is only needed to run the components without Docker.

### Software

- SemT-backend v2.0.0: [https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0](https://github.com/I2Tunimib/I2T-backend/releases/tag/v2.0.0)
- SemT-UI v2.0.0: [https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0](https://github.com/I2Tunimib/I2T-frontend/releases/tag/v2.0.0)

### Summary of installation steps

1. Clone and configure SemT-backend, then start it with Docker Compose.
2. Clone SemT-UI, point it to the backend API, then start it with Docker Compose.
3. Open the UI in a browser and log in.

### Detailed steps

**1. SemT-backend** (REST API, default port 3003)

```bash
git clone https://github.com/I2Tunimib/I2T-backend.git
cd I2T-backend
cp .env-sample .env        # then edit .env (see below)
docker compose up -d --build
```

The backend stores datasets, tables, users and operation logs as JSON files in its `public/` folder, so no database is needed. A default user is created on first start. The main `.env` settings are:

- Core: `API_PORT`, `JWT_SECRET`, `FRONTEND_URL`, `BACKEND_URL`
- Optional Keycloak login: `KEYCLOAK_*`
- Optional LLM features (compliance reports, LLM modifier and reconciler): `LLM_ADDRESS`, `LLM_KEY`, `LLM_MODEL`, `LLM_PROVIDER`
- Optional enrichment services (e.g. `ALLIGATOR`, `LAMAPI`, `GEONAMES`, `HERE_API_KEY`): see the backend README and the [configuration guide](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/config/)

**2. SemT-UI** (web application, served by nginx)

```bash
git clone https://github.com/I2Tunimib/I2T-frontend.git
cd I2T-frontend
cp .env-sample .env        # set VITE_BACKEND_API_URL, e.g. http://localhost:3003/api
docker compose up -d --build
```

The UI is available at `http://localhost:3000` (or the port set in `PORT`). `VITE_*` variables are read when the image is built, so rebuild the image after changing them. The rest of the runtime configuration is fetched from the backend (`GET /api/config`).

For production, put both components behind an HTTPS reverse proxy and expose only the API routes of the backend. Do not serve the backend `public/` data folder directly.

Detailed steps: [deployment guide](https://i2tunimib.github.io/I2T-docs/technical-manual/deploy/) and the README of each repository.

## **How To Use**

Refer to SemT-X online documentation: [https://i2tunimib.github.io/I2T-docs/user-manual/resources/](https://i2tunimib.github.io/I2T-docs/user-manual/resources/)


## **Other Information**

n/a

## **OpenAPI Specification**

The backend serves its OpenAPI (Swagger) specification: an interactive UI at `<backend-url>/api/docs` and the JSON specification at `<backend-url>/api/docs.json`. An overview of the routes is in the [REST API reference](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/api-specifications/routes-overview/).

## **Additional Links**

* Online documentation: [https://i2tunimib.github.io/I2T-docs/](https://i2tunimib.github.io/I2T-docs/)
* Video introduction: [https://www.youtube.com/watch?v=vl11KucxCT0](https://www.youtube.com/watch?v=vl11KucxCT0)
* Video tutorial: [https://www.youtube.com/watch?v=XMfRQueX48M](https://www.youtube.com/watch?v=XMfRQueX48M)
* More videos and papers: [Resources](https://i2tunimib.github.io/I2T-docs/user-manual/resources/)
