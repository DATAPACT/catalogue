### Consent Manager V.1

- Release date: 2026-12-03
- Repository: https://github.com/DATAPACT/Consent-Manager
- Release/tag: N/A — no formal GitHub releases are published in the repository
- Release owner/contact: Dr Jaime O Salas j.o.salas@soton.ac.uk
- Previous version: N/A
- Status: stable

### Summary
[What this release changes and who benefits.]

### Tool update

**February 2026**
- 9 February: Started decoupling firebase from functions and replaced with MongoDB.
- 17 February: Removed references to UPCAST project.

**March 2026**

**May 2026**
- 12 May: Implemented initial functionality to login through email link.
- 19 May: Integrated Keycloak and MongoDB for authentication.
- 29 May: Fully decoupled firebase from contracts and authentication.

**June 2026**
- 10 June: Added verification for email tokens.

**July 2026**
- 8 July: Improved API calls and signatures, and moved database components to the back-end.
- 9 July: Improved API calls for authentication and requests.
- 17 July: Updated negotiation objects to align with the current version of the Negotiation Manager.
- 23 July: Improved API calls for the ontology services in the consent manager.
- 27 July: Began localisation efforts from English to Greek and Spanish.

**August 2026**
- 4 August: Added email server parameters to send consent requests to users.
- 14 August: Implemented the ability to name unregistered users and the ability to send emails for expired tokens.
- 19 August: Added labels for additional languages (Spanish and Greek) for the consent request editor.

**September 2026**
- 30 September: Improved stability.

**October 2026**
- 1 October: Improved how ODRL policies are parsed and translated to the internal request objects.

**November 2026**
- 2 November: Additional fixes to authentication and contracting functionalities.
- 23 November: Added automated Cypress tests.


### Requirements and compatibility
- Supported platforms/runtimes: 
    - Node 20+
    - Docker for containerised deployment.
    - Docker Compose for service deployment.
    - A web browser for accessing the graphical dashboard and Swagger API interface.

- Dependencies/integrations:
    - Node dependencies listed in the repository's `package.json`.
    - Docker and Docker Compose for containerised deployment.
    - OpenAPI for API functionality.
    - RDF/ODRL for consent requests.
- Compatibility with previous versions: N/A
- Known limitations: None known

### Upgrade and migration [If relevant]
No migration needed.

### Installation and deployment

**Docker-based installation (full application)**

The repository provides a Docker-based deployment that exposes the applications and API through port 8031 by default.

1. Make sure Docker is installed and running.
2. Follow the instructions to setup the [DIPS Local Development](https://github.com/DIPS-Tools/dips-local-dev)
2. Navigate to the directory `Consent-Manager` of the repository.
3. Run:

   `docker compose up -d`

4. Wait for the Docker image to be created.
5. Open the dashboard:

   http://localhost:5173/consent-manager/

   The Swagger API documentation is available at:

   http://localhost:8019/consent-manager-api/docs

### Security, privacy, and data handling [if relevant]
The repository documents configurable limits for API request sizes, evaluation timeouts and request rates, as well as SMTP servers.

These settings allow operators to configure certain resource and request-handling limits.

As part of the DIPS Tools environment, data is stored in a MongoDB instance. This may contain personal data, but the minimal data for the consent manager to function is a name, email address and password to create an account.  Keycloak is used for authentication and the granting of tokens. For applications that require high level of security, it is advisable to deploy the Consent Manager in a secure and closed environment.

### Documentation
- Tool description and User guide: https://github.com/DATAPACT/Consent-Manager/blob/main/README.md
- API/technical reference: https://github.com/DIPS-Tools/Consent-Manager/blob/main/server/openapi.yaml

### Demo and media (if available)
- Demo video: https://github.com/DIPS-Tools/Consent-Manager/blob/main/ConsentManagerDemoISWCFinal.mp4

## Acknowledgements
The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)