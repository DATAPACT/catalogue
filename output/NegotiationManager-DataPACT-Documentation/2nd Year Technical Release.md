### Negotiation Manager — Y2 Update

- Latest source update covered: 2026-10-22
- Repository: https://github.com/DATAPACT/Negotiation-Tool
- Release owner: University of Southampton

### Summary

The Negotiation Manager provides a web interface and APIs for negotiating data sharing agreements over ODRL policies, dataset metadata and natural-language clauses. The Y2 update integrates Keycloak authentication and user mapping, improves the login interface and deployment paths, and supports accounts with both Consumer and Provider roles.

### Tool update

**March 2026**

- Imported the updated DIPS implementation.

**April 2026**

- Integrated Keycloak, user registration/mapping and organisation/profile attributes into the shared realm/database.

**May 2026**

- Refactored authentication, updated PolicyEngine and removed the earlier claim-enrichment functions.

**June 2026**

- Updated the API and GUI, added environment examples and login protection.

**July 2026**

- Updated the login UI and added base-path and project-name handling.

**August 2026**

- Migrated `username_email` to `email`, updated host configuration and ontology handling, used the rendered CSRF token and improved action feedback.

**September 2026**

- Updated allow-list handling, fixed proxy-prefix behaviour and revised negotiation creation.

**October 2026**

- Supported accounts with both Consumer and Provider roles in mapping, models and UI.

### Requirements and compatibility

- Supported platforms/runtimes:
  - Python 3.10 and a Java runtime, matching the Dockerfiles.
  - Docker and Docker Compose for containerised deployment.
  - A web browser for the user interface and Swagger API documentation.
- Dependencies/integrations:
  - Python dependencies listed in `requirements.txt`, including Django and FastAPI.
  - MongoDB, Keycloak and Kafka.
  - Contract Service and the PolicyEngine submodule.
- Compatibility with previous versions:
  - Review clients and records using `username_email`, which has changed to `email`.
  - Update role mappings, login redirects and deployment paths to match the current configuration.
- Known limitations:
  - The source README describes parts of the service and user interface as under construction.

### Upgrade and migration

Back up MongoDB, Django database state and configuration before upgrading. Update the source and PolicyEngine submodule, review Keycloak user and role mapping, and align the proxy paths and login redirects. Apply Django migrations as required by the web service startup. No automated MongoDB migration is provided in the supplied documentation.

### Installation and deployment

Use the integrated local-development workspace. The source `docker-compose.example.yml` assumes sibling services, including MongoDB, Keycloak, Kafka and the Contract Service.

1. Initialise source submodules with `git submodule update --init --recursive`.
2. Configure the environment using `example.env` as a reference, including authentication, database, messaging and Contract Service settings.
3. Start the supporting services according to the workspace instructions.
4. From the workspace directory, run:

   `docker compose up -d --build negotiation-web negotiation-api`

The supplied workspace publishes the web service on port `8001` and the API on port `8002`. The default web path is `/negotiation` and the API prefix is `/negotiation-api`; project settings can add a prefix. Configure the proxy and Keycloak redirects consistently.

Further installation and workflow instructions are available in the [User Documentation](<User documentation.md>).

### Security, privacy, and data handling

The API verifies Keycloak tokens and maps users into application records. The web interface uses login protection and CSRF handling. MongoDB stores negotiation records, policies and participant information; Kafka carries workflow events, and the Contract Service manages associated agreements. Configure deployment-specific credentials, allowed hosts, trusted origins and cookie settings.

### Documentation

- [Tool description](README.md)
- [User Documentation](<User documentation.md>)
- [Second Year Release Summary](<2nd Year Release Summary.md>)
- [Source code and API implementation](https://github.com/DATAPACT/Negotiation-Tool)

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
