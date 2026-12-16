# RepuLink-Tool V2.0

- **Release date:** 08/12/2026
- **Repository:** https://github.com/DIPS-Tools/RepuLink/
- **Release owner/contact:** [Wenbo Wu](https://github.com/hiwwb). Contact through [GitHub repository](https://github.com/DIPS-Tools/RepuLink/issues).
- **Previous version:** [V1.0](https://github.com/DIPS-Tools/RepuLink/commit/543040f37e5b66041c2325af2fca34e3879396f1)
- **Status:** stable

### Summary

RepuLink-Tool is a full-stack reference implementation of a two-layer trust and reputation model. It combines feedback from direct interactions between users with social endorsements to calculate local trust scores and network-wide reputation scores.

The implementation introduces accountability into the endorsement process through Backward Endorsement Penalty and Reward Propagation (BEPP/BERP). This mechanism allows the reputation of endorsers to be affected by the subsequent behaviour of the people they endorse.

The tool provides an interactive demonstration of the model, including user interactions, endorsements, reputation calculations, reputation history and trust network visualisations. It is intended for researchers, developers and organisations interested in explainable trust and reputation systems.

The implementation accompanies the research paper by Wenbo Wu and George Konstantinidis, "Enforcing Trust Accountability with Backward Propagation" (KDD '26).

### Tool update

The current repository provides the following capabilities:

**Trust and reputation management**
- Users can establish interactions through a request-and-response workflow.
- Completed interactions can be rated on a scale from -5 to +5, with optional comments.
- Users can endorse other users by assigning a confidence level.
- Local trust scores are calculated from direct interaction feedback.
- Global reputation scores incorporate both interaction feedback and social endorsements.
- BEPP/BERP mechanisms propagate penalties and rewards backwards through endorsement relationships, introducing accountability for endorsers.
- Reputation scores are automatically recalculated following ratings and endorsements.

**Visualisation and user interface**
- A dashboard displays current reputation scores, relative rankings and reputation trends.
- An interactive trust network graph visualises relationships between users.
- Graph nodes communicate trust levels through colour and interaction volume through node size.
- Users can explore their interaction history and reputation information.

**Identity and administration**
- Authentication and account management are integrated with Keycloak and an external User Management Service.
- User profile management, password changes and administrator functions are provided.

**Technical implementation**
- FastAPI-based backend and React 19 frontend.
- SQLModel and PostgreSQL for application data.
- Alembic for database migrations.
- TanStack Router and TanStack Query for frontend routing and data management.
- React Flow for network visualisation and Recharts for reputation trends.
- Docker Compose and Traefik for deployment.

No specific performance improvements, deprecated features or release-specific bug fixes could be verified from the available release history.

### Requirements and compatibility

- **Supported platforms/runtimes:** Docker-compatible environments. Local development requires Docker and Docker Compose. Production deployment is documented for a server running Docker Engine.
- **Backend:** Python-based FastAPI application, SQLModel, Pydantic, SQLAlchemy, PostgreSQL and Alembic.
- **Frontend:** React 19, TanStack Router, TanStack Query, Tailwind CSS, shadcn/ui, React Flow and Recharts.
- **Database:** PostgreSQL 17, as specified in the Docker Compose configuration.
- **Identity integration:** A reachable Keycloak instance supporting OpenID Connect (OIDC), together with the companion User Management Service.
- **Deployment infrastructure:** Docker Compose and Traefik. A domain name and DNS configuration are required for the documented production deployment.
- **Compatibility with previous versions:** No versioned upgrade path or backward-compatibility guarantees have been documented. Compatibility with earlier deployments should be verified before upgrading.
- **Known limitations:**
  - Authentication and account creation depend on external Keycloak and User Management Service infrastructure.
  - The deployment server must have network connectivity to both identity services.
  - Password recovery currently requires administrator assistance
  - The tool is a research demonstrator/reference implementation rather than a documented production-grade reputation service.

### Upgrade and migration

For existing deployments:

- Back up the PostgreSQL database before updating the application.
- Review the Alembic migrations before deploying new code.
- The deployment configuration runs database migrations automatically through the `prestart` container using `alembic upgrade heads`.
- Rebuild the backend and frontend Docker images when deploying code changes.
- Verify Keycloak and User Management Service connectivity after deployment.
- Check authentication, interactions, endorsements and reputation calculations after upgrading.

Rollback should be planned carefully because database migrations may not be reversible without restoring a compatible database backup.

### Installation and deployment

**Local development**

Requirements:
- Docker and Docker Compose.
- A configured `.env` file.
- Accessible Keycloak and User Management Service instances.

Clone the repository:

```bash
git clone https://github.com/DIPS-Tools/RepuLink.git
cd RepuLink
```

Configure the `.env` file, including the connection details for Keycloak and the User Management Service.

Start the application:

```bash
docker compose watch
```

Once the services have started, the following local interfaces are available:

- Frontend: http://localhost:5173
- Backend API documentation: http://localhost:8000/docs
- Adminer database interface: http://localhost:8080

**Production deployment**

For server deployment, follow the repository's deployment guide.

The documented process includes configuring Docker Engine, Traefik, HTTPS, environment variables and the required external identity services.

Build and start the production stack:

```bash
docker compose -f docker-compose.yml build
docker compose -f docker-compose.yml up -d
```

The development override configuration should not be used for production deployment.

Full instructions: https://github.com/DIPS-Tools/RepuLink/blob/main/deployment.md

### Security, privacy, and data handling

- Authentication, signup and password management are delegated to an external Keycloak instance and companion User Management Service.
- RepuLink maintains its application data in a PostgreSQL database.
- The deployment guide identifies the PostgreSQL Docker volume (`app-db-data`) as the persistent application storage requiring regular backups.
- The user guide documents the collection of personal and organisational information, including names, email addresses, organisation details, addresses, VAT numbers and telephone numbers.
- Password credentials are managed by the external identity infrastructure rather than by RepuLink itself.
- Production deployment supports HTTPS through Traefik.
- Operators are responsible for configuring secure environment variables, database credentials, application secrets, access controls and backups.
- The repository includes a security policy, although its vulnerability-reporting contact should be verified with the project maintainers before publication.


### Documentation

- **Tool description:** https://github.com/DIPS-Tools/RepuLink/blob/main/README.md
- **User guide:** https://github.com/DIPS-Tools/RepuLink/blob/main/USER_GUIDE.md
- **API/technical reference:** https://github.com/DIPS-Tools/RepuLink/blob/main/openapi.json
- **Deployment guide:** https://github.com/DIPS-Tools/RepuLink/blob/main/deployment.md
- **Development guide:** https://github.com/DIPS-Tools/RepuLink/blob/main/development.md
- **Research paper:** https://github.com/DIPS-Tools/RepuLink/blob/main/paper/RepuLink.pdf

### Demo and media

- **Source code and demonstration:** https://github.com/DIPS-Tools/RepuLink/

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
