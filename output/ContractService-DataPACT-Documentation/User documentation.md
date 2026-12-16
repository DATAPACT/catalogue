# User Documentation

The main documentation for the Contract Service is available in the [source repository](https://github.com/DATAPACT/Contract_Service).

## Installation

The source Docker image uses Python 3.11. The service requires MongoDB and a configured Keycloak realm; the standalone Compose file supplies MongoDB 7 but does not provision Keycloak. Python dependencies are listed in the source repository's `requirements.txt`. Some text-generation and summary features also require the configured model service and its credentials.

Run the following in the **Contract Service source checkout**, not this documentation repository:

```bash
cp env_example .env
```

Edit `.env` for your deployment. Set MongoDB credentials and database settings (`MONGO_USER`, `MONGO_PASSWORD`, `MONGO_HOST`, `MONGO_PORT`, `MONGO_DB`), and configure Keycloak issuer, JWKS URL, audience and client settings. The Compose file overrides the database host and port with `mongo:27017`. Set model-service credentials where required by the features you use. Use deployment-specific values rather than example credentials.

```bash
docker compose up -d --build
docker compose logs api
```

The standalone Compose file publishes the API on port **8866** and MongoDB on host port **27088**. Stop the services with `docker compose down`; retain the database volume when preserving contracts.

For manual development, provide MongoDB and Keycloak first, then run:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn contract_service_api:app --host 0.0.0.0 --port 8866
```

The API serves `/docs` and `/openapi.json`. Its configured public root path is `/contract-service-api`, or `/<COMPOSE_PROJECT_NAME>/contract-service-api`. A reverse proxy must route that prefix to the application for generated Swagger URLs to work. Direct development requests use `http://localhost:8866`; use the configured proxy address for the integrated Swagger UI.


## How to use

1. Obtain a valid Keycloak token for the configured service and use it as a bearer token for authenticated API operations.
2. Submit participant details, policy terms and a contract type to `POST /contract/create`. Use the OpenAPI schema for the current request structure; `dsa` selects a data sharing agreement and `pda` selects the consent-related generation branch.
3. Keep the returned `contract_id`. Retrieve the text through `GET /contract/get_contract/{contract_id}` or the structured request through `GET /contract/get_request_body/{contract_id}`.
4. Update a contract with `PUT /contract/update/{contract_id}` and record participant signatures through `PUT /contract/sign_contract/{contract_id}`.
5. Download the resulting PDF through `GET /contract/download/{contract_id}`.

Additional APIs support contract search, text differences, summaries and ODRL-to-natural-language translation.

