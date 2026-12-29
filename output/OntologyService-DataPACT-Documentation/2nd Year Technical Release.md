### Ontology Service — V2.0

- **Release date:** 29/12/2026
- **Repository:** https://github.com/DIPS-Tools/Ontology_Service
- **Release owner/contact:** [Paolo Pareti](https://github.com/paolo7)
- **Status:** Beta

### Summary

Ontology Service includes a FastAPI-based service for storing and managing ontologies and their associated metadata. It also provides functions to extract ODRL-relevant terms, such as actions and purposes, from ontologies.

The service is intended to support applications that need to manage ontology information and retrieve terms relevant to data usage policies in ODRL.

### Tool update

The current capabilities supported are:

- Storage and management of ontologies.
- Storage and management of ontology metadata, including the user who created an ontology and its creation date.
- Extraction of ODRL-relevant terms, including lists of actions and purposes.
- Integration with external SPARQL endpoints for ontology storage and queries.


### Requirements and compatibility

- **Supported platforms/runtimes:** Docker-compatible environments or manual Python deployment.
- **Dependencies:** FastAPI, Uvicorn, SPARQLWrapper and python-multipart.
- **External integration:** A SPARQL endpoint supporting SELECT, ASK and SPARQL UPDATE queries. Apache Jena Fuseki is the documented tested implementation.
- **Triplestore requirements:** A default graph containing the default ontology, which is used by ODRL-specific queries when no domain-specific ontology is selected.
- **Configuration:** SPARQL_ENDPOINT, SPARQL_UPDATE_ENDPOINT, DEFAULT_ONTOLOGY_IRI and DEFAULT_METADATA_IRI.
- **Authentication:** Username and password credentials for accessing the triplestore, configured through environment variables.
- **Known limitations:** The service requires an external SPARQL-compatible triplestore.

### Upgrade and migration

No migration necessary for this release.

### Installation and deployment

**Docker installation**

1. Configure the SPARQL endpoint connection in `sparql_client.py`.
2. Configure the required environment variables in the `.env` file:
   - `USERNAME`: Username for accessing the triplestore.
   - `PASSWORD`: Password for accessing the triplestore.
3. Configure the SPARQL endpoint settings and optional ontology and metadata graph IRIs.
4. Build and start the Docker container:

```bash
docker compose build
docker compose up
```

The Docker Compose configuration maps host port 8009 to container port 80 by default.

The API documentation is available under the `/docs` path. The README gives `http://127.0.0.1:8000/docs` as an example; the actual address depends on the configured port mapping.

**Manual installation**

1. Configure the SPARQL connection and environment variables.
2. Install the dependencies:

```bash
pip install fastapi uvicorn SPARQLWrapper python-multipart
```

3. Start the application:

```bash
uvicorn main:app --reload
```

4. Access the API documentation at:

`http://127.0.0.1:8000/docs`

### Security, privacy, and data handling

- Ontologies and their metadata are managed through the service and stored in the configured external triplestore.
- Access to the triplestore uses username and password authentication.
- Credentials are supplied through environment variables in the `.env` configuration.
- Operators are responsible for securing credentials, configuring access to the SPARQL endpoint and protecting the underlying triplestore.


### Documentation

- **Tool description:** https://github.com/DIPS-Tools/Ontology_Service/blob/main/README.md
- **API/technical reference:** Interactive FastAPI documentation available at `/docs` after deployment.
- **Source code:** https://github.com/DIPS-Tools/Ontology_Service
- **License:** MIT.

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).