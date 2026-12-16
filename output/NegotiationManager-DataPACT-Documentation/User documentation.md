# User Documentation

The main documentation for the Negotiation Manager is available in the [source repository](https://github.com/DATAPACT/Negotiation-Tool).

## Installation

The application comprises a Django web interface and FastAPI service. The Dockerfiles use Python 3.10 and install a Java runtime. Dependencies include MongoDB, Keycloak, Kafka for messaging, and the Contract Service. The PolicyEngine submodule and Python packages in `requirements.txt` are also needed.

Use the integrated DIPS local-development checkout, with the Negotiation Manager source located in `Negotiation-Tool`. The source's `docker-compose.example.yml` describes a multi-service workspace; it is not a standalone Compose file to run inside the documentation repository or an isolated Negotiation Manager checkout.

1. Initialise the source submodules with `git submodule update --init --recursive` from the source checkout.
2. Use `example.env` as the configuration reference. Configure MongoDB, Keycloak, Kafka, the Contract Service URL, Django host/origin settings and the public application paths. Keep credentials specific to your deployment.
3. Configure and start the supporting services in the workspace using its deployment instructions.
4. From the workspace containing the integrated `docker-compose.yml`, build and start the application:

```bash
docker compose up -d --build negotiation-web negotiation-api
```

The supplied workspace maps the web service to host port **8001** (container 8000), and the API to host port **8002** (container 8001). Container-to-container URLs use service names and container ports; browser URLs use the published host or proxy address. For example, `API_CONTRACT_SERVICE_URL` can use `http://contract-service:8866` inside the Compose network.

The default web application prefix is `/negotiation`; `APP_BASE_PATH` or `COMPOSE_PROJECT_NAME` can change it. The API public root path is `/negotiation-api`, optionally preceded by the project name. Configure the proxy consistently and use its public address to access the UI and Swagger `/docs`; `/openapi.json` must resolve through the same API prefix.

For local UI development, keep the API and dependencies running, install `requirements.txt` in a Python 3.10 virtual environment, then run:

```bash
python manage.py migrate --noinput
python manage.py runserver 0.0.0.0:8000
```

Django migrations are part of the current web Dockerfile startup. Negotiation records and mapped users are stored in MongoDB; this does not remove Django's own database requirements.


## How to use

1. Sign in through the configured Keycloak flow. Ensure the account is mapped to the appropriate organisation and Consumer and/or Provider role.
2. As a provider, create an offer with the relevant policy and dataset information.
3. As a consumer, create a request or negotiation and review the ODRL policy, resource description and natural-language terms.
4. Exchange requests and counter-offers, reviewing changes before accepting terms.
5. Use the consumer acceptance/verification and provider agreement actions as required by the workflow.
6. Review the generated contract and record participant signatures through the integrated Contract Service workflow where configured.
7. Finalise the negotiation and retrieve its associated contract for download.

Use two accounts when testing both parties independently. Accounts with both roles can act in either capacity; a dual-role account does not remove the need to identify the parties to each negotiation.

