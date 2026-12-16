### ODRL Engine V.2

- Release date: 2026-10-25
- Repository: https://github.com/DATAPACT/ODRL-Engine
- Release/tag: N/A — no formal GitHub releases are published in the repository
- Release owner/contact: [Dr Paolo Pareti, University of Southampton](https://www.southampton.ac.uk/people/67xxy8/doctor-paolo-pareti)
- Previous version: [V.1](https://github.com/DATAPACT/ODRL-Engine/commit/02bd188fc6a0c3800f98cbdce4282d39bd263e94)
- Status: stable

### Summary

The ODRL Engine is an integrated suite for inspecting, processing, validating and evaluating ODRL policies. Its main components include the OVAL Policy Evaluator, the DIPS ODRL Validator, the ODRL Policy Generator and the State-of-the-World Generator.

The 2026 developments significantly extend the engine's ODRL 2.2 validation capabilities, policy evaluation functionality and access-control support. They also introduce synthetic policy generation improvements, scalability testing, API extensions, dynamic ontology loading and Docker-based deployment with a graphical dashboard.

These developments benefit organisations and developers working with ODRL-based data usage policies, policy compliance monitoring, automated policy validation and access-control enforcement.

### Tool update

The following developments are recorded in the 2026 changelog, in chronological order:

**February 2026**
- 10 February: Introduced date-aware constraint evaluation in the ODRL evaluator.
- 17 February: Added initial support for multi-policy evaluation.

**April 2026**
- 15 April: Added evaluator support for obligations, consequences, duties and remedies, together with automated tests.
- 28 April: Introduced an initial framework for scalability experiments.
- 29 April: Extended synthetic policy generation with the generation and configuration of ODRL duties and remedies.

**May 2026**
- 1 May: Decoupled evaluation functions and expanded scalability testing for larger datasets.
- 5 May: Extended synthetic policy generation to cover consequences of permission duties and remedies, and introduced streaming evaluation, with expanded automated tests.
- 6 May: Added full support for ODRL logic constraints, including nested constraints, with dedicated tests.

**June 2026**
- 2 June: Implemented Docker deployment infrastructure.

**July 2026**
- 14 July: Added a graphical user interface dashboard and Docker-based service deployment, integrating the validator, ODRL policy generator and State-of-the-World generator applications.
- 31 July: Extended the API with streaming evaluation and policy feature extraction.

**August 2026**
- 18 August: Completed support for policy-level assignees, parties, targets and actions, including arbitrary date datatypes in left operands.
- 19 August: Introduced a major ODRL validation overhaul, including a validation API, validator application, file-based validation and comprehensive tests based on the ODRL 2.2 specification.
- 26 August: Introduced an access-control evaluation mode with configurable access-request evaluation semantics, including conflict strategies, treatment of unspecified events and duties.
- 27 August: Added reasoning support for `includedIn` and `partOf`, with expanded unit-test coverage.
- 28 August: Extended access-control evaluation with set operators, RDF-list operands and an API endpoint for evaluating access requests.

**September 2026**
- 2 September: Introduced stricter ODRL validation, including validation of constraint operands against the ODRL-defined operand list, with support for atomic, compound and compact policies.

**October 2026**
- 13 October: Strengthened ODRL policy validation to capture additional types of errors and ensured that all test cases pass ODRL validation.
- 21 October: Added dynamic ontology loading to OVAL. Ontologies can now be loaded by reading the profile URLs specified in a policy and attempting to resolve them as RDF files.
- 25 October: Implemented support for `odrl:isA`.

### Requirements and compatibility

- Supported platforms/runtimes:
  - Python 3.12 (version tested according to the README).
  - Docker for containerised deployment.
  - Docker Compose for service deployment.
  - A web browser for accessing the graphical dashboard and Swagger API interface.

- Dependencies/integrations:
  - Python dependencies listed in the repository's `requirements.txt`.
  - Docker and Docker Compose for containerised deployment.
  - FastAPI for API functionality.
  - Streamlit for the graphical applications.
  - RDF/ODRL and SHACL-based policy validation and processing.
  - Dynamic ontology resolution through profile URLs specified in policies.

- Compatibility with previous versions:
  - The 2026 changes extend the existing ODRL Engine functionality to more of the ODRL specification. Compatibility with valid ODRL policies previously accepted by V.1 is maintained.

- Known limitations:
  - The older Google Colab interface is available but is no longer actively maintained.

### Upgrade and migration

No migration is necessary, as the V.2 contains the first version of API and GUI. As a stateless application, no database requires migration. 

For existing deployments, it is advisable to:
- Review the changes to ODRL validation, particularly the stricter validation rules introduced in August, September and October 2026.
- Test existing ODRL policies against the updated validator.
- Re-run existing evaluation and access-control test cases.
- Verify compatibility of custom policy profiles and ontology URLs with dynamic ontology loading.
- Back up existing configuration and policy data before replacing a deployed version.


### Installation and deployment

**Docker-based installation (full application)**

The repository provides a Docker-based deployment that exposes the applications and API through port 8031 by default.

1. Make sure Docker is installed and running.
2. Navigate to the root directory of the repository.
3. Run:

   `docker compose up -d`

4. Wait for the Docker image to be created.
5. Open the dashboard:

   http://localhost:8031/odrl-engine-dashboard/

   The Swagger API documentation is available at:

   http://localhost:8031/api/docs

The individual applications are accessible at:

- Monitoring evaluator: http://localhost:8031/evaluator-for-monitoring/
- Access-request evaluator: http://localhost:8031/evaluator-of-access-requests/
- Validator: http://localhost:8031/validator/
- ODRL policy generator: http://localhost:8031/odrl-generator/
- State-of-the-World generator: http://localhost:8031/sotw-generator/

**API-only Docker installation**

For deployments requiring only API functionality, the repository recommends using the API-only Docker image to avoid nginx-related performance issues.

1. Make sure Docker is installed and running.
2. Navigate to the root directory of the repository.
3. Run:

   `docker compose -f docker-compose.api.yml up -d --build`

The API is then available at:

http://localhost:8032/

Swagger documentation:

http://localhost:8032/docs

**Manual installation**

The ODRL Engine can also be used as a Python library.

Requirements:
- Python 3.12 (tested).
- Install the dependencies listed in `requirements.txt`.

Further instructions are available in the Python Functions documentation:

https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/python_interface.md

**Configuration**

The `.env` file supports the following configuration variables:

- `ODRL_BASE_PATH`
- `ODRL_EXTERNAL_PREFIX`
- `ODRL_MAX_BODY_SIZE_MB`
- `ODRL_EVAL_TIMEOUT_SECONDS`
- `ODRL_RATE_LIMIT_RPS`
- `ODRL_STREAMLIT_MAX_BODY_SIZE_MB`
- `ODRL_STREAMLIT_WS_TIMEOUT_SECONDS`
- `ODRL_STREAMLIT_MAX_CONN_PER_IP`

The repository provides an `.env.example` file with the configuration structure.

### Security, privacy, and data handling

The repository documents configurable limits for API request sizes, evaluation timeouts and request rates, as well as Streamlit request sizes, WebSocket timeouts and concurrent connections per IP.

These settings allow operators to configure certain resource and request-handling limits.

As a stateless application it does not store data. For applications that require high level of security, it is advisable to deploy the Policy Engine in a secure and closed environment.

### Documentation

- Tool description: https://github.com/DATAPACT/ODRL-Engine/blob/main/README.md
- Change log: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/whats_new.md
- User guide — Evaluator: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/user_guides/evaluator/user_guide_evaluator.md
- User guide — Validator: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/user_guides/validator/user_guide_validator.md
- API/technical reference: https://dips.soton.ac.uk/odrl-engine/api/docs
- Python interface: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/python_interface.md
- Evaluator feature support: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/evaluator_feature_support.md
- Unit tests: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/unit_tests.md
- Experimental evaluation and scalability: https://github.com/DATAPACT/ODRL-Engine/blob/main/documentation/experiments.md

### Demo and media

- Live demo: https://dips.soton.ac.uk/odrl-engine/odrl-engine-dashboard/
- Demo video: https://github.com/DATAPACT/ODRL-Engine/blob/main/resources/Policy_Evaluation_Demo_July_2026.mp4

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
