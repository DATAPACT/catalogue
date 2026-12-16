### Contract Service — Y2 Update

- Latest source update covered: 2026-09-14
- Repository: https://github.com/DATAPACT/Contract_Service
- Release owner: University of Southampton

### Summary

The Contract Service creates, stores and manages data sharing and consent-related contracts. The Y2 update integrates Keycloak authentication and user mapping, improves organisation and email handling, and updates proxy-prefix support, ODRL translation and validity-period formatting. These changes support integration with the Negotiation Manager and Consent Manager.

### Tool update

**April 2026**

- Added Keycloak SSO and an iframe token bridge; integrated authentication and mapped users into the shared database/realm.

**May 2026**

- Refined token handling, removed the older claim-enrichment path and updated access-token verification.

**June 2026**

- Updated organisation formatting.

**July 2026**

- Updated the Docker image and API implementation.

**August 2026**

- Migrated from `username_email` to `email` and integrated service optimisations.

**September 2026**

- Corrected proxy-prefix handling, updated ODRL translation and validity-period formatting.

### Requirements and compatibility

- Supported platforms/runtimes:
  - Python 3.11, matching the Docker image.
  - Docker and Docker Compose for containerised deployment.
- Dependencies/integrations:
  - Python dependencies listed in `requirements.txt`.
  - FastAPI, MongoDB and Keycloak.
  - Negotiation Manager and Consent Manager.
  - Model-service configuration for text-generation and summary features.
- Compatibility with previous versions:
  - Clients using `username_email` must be updated to use `email`.
  - Service URLs must match the current port and proxy-prefix configuration.

### Upgrade and migration

Back up the database and configuration before upgrading. Review user mapping, participant and organisation fields, and client payloads against the current API schema. Update Keycloak settings and service URLs, then check existing contracts and newly generated agreements. No automated database migration is provided in the supplied documentation.

### Installation and deployment

1. Navigate to the Contract Service source directory.
2. Copy `env_example` to `.env` and configure MongoDB, Keycloak and any required model-service settings.
3. Start the service:

   `docker compose up -d --build`

The API uses port `8866`. The standalone Compose configuration includes MongoDB; Keycloak must be configured separately. The public API prefix is `/contract-service-api`, optionally preceded by `COMPOSE_PROJECT_NAME`. Configure the reverse proxy to serve `/docs` and `/openapi.json` under that prefix.

Manual installation and API usage are described in the [User Documentation](<User documentation.md>).

### Security, privacy, and data handling

Contract operations use Keycloak authentication and participant access checks. Contracts and signatures are stored in MongoDB and can be exported as PDFs. These records may contain names, email addresses and organisation details. Where model-backed processing is enabled, contract text may be sent to the configured model service. Review generated agreement text before use.

### Documentation

- [Tool description](README.md)
- [User Documentation](<User documentation.md>)
- [Second Year Release Summary](<2nd Year Release Summary.md>)
- [Source code and API implementation](https://github.com/DATAPACT/Contract_Service)

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
