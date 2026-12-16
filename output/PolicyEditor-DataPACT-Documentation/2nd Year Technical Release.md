### ODRL Editor V.2

- Release date: 2026-10-25
- Repository: https://github.com/DATAPACT/ODRL_Editor_Demo_v2
- Release/tag: N/A — no formal GitHub releases are published in the repository
- Release owner/contact: Dr Chris Maidens - c.maidens@soton.ac.uk
- Previous version: [V.1](https://github.com/DATAPACT/Policy-Editor)
- Status: Development continues - But stable for deployment in user workflows

### Summary

The Policy Editor tool provides an intuitive graphical user interface that allows users to create and validate new ODRL policies from scratch. 
The Policy Editor also allows users to integrate domain specific vocabularies and ontologies, which can then be seamlessly integrated with the Policy Editor to define policies with application-relevant terms. 
It is evolving towards providing reference edit capabilities to match the ODRL 2.2 specification.

### Tool update

A new github repository has been created to ring-fence the development achieved over past period.

**In this release, we have majorly reworked the UI and processing capabilities from the previous DataPACT editor.**

Notably, we have simplified and extended profile support along with dynamic validation and policy output checking.
We have also extended support for rule specification. Notably full logical refinement/constraint and Duty/Remedy/Consequence support.
We have also greatly improved the user configurabilty capablities to allow better seamless integration with user workflows.

### Requirements and compatibility

- Supported platforms/runtimes:
  - Python 3.12.
  - Javascript/Typescript/React/node.js
  - Docker for containerised deployment.
  - Docker Compose for service deployment.
  - A web browser for accessing the UI.

- Dependencies/integrations:
  - Python dependencies listed in the repository's `requirements.txt`.
  - Docker and Docker Compose for containerised deployment.
  - FastAPI for API functionality.
  - RDF/ODRL and SHACL-based policy validation.
  - Dynamic ontology resolution through profile URLs specified in policies.

- Compatibility with previous versions:
  - The 2026 changes greatly extend the existing ODRL Editor functionality and ODRL specification coverage. 
- Known limitations:
  - Will currently only safely load policies previously created by the editor, but this restriction is to be lifted through an ongoing more flexible loader development.

### Upgrade and migration

No migration path is available. It should be a like for like replacement within business flows.


### Installation and deployment

## **How To Install With Docker**

This project comes with a docker image which you can start on port 3050 (or choose another port by modifying `docker-compose.yml`).

### Instructions

1. Make sure you have Docker installed and running
2. After cloning (or otherwise) a copy of this repository, go to the the root directory of this project and run command `docker compose up -d --build`
3. Wait for the image to be created
4. You should then be able to access the application via browser at http:localhost:3050

#### Additional Configuration

None currently.

## **How To Install Without Docker**

### Requirements

Install python (with requirements.txt) and node.js (with Vite)

In the backend directory - python main.python
In the frontend directory - npm run dev

You should now be able to access the application via browser at http:localhost:5173

### Security, privacy, and data handling

As a stateless application it does not store data. For applications that require high level of security, it is advisable to deploy the Policy Editor in a secure and closed environment.

### Documentation

- Tool description: https://github.com/DATAPACT/ODRL_Editor_Demo_v2/blob/main/readme.md
- User guide: https://github.com/DATAPACT/ODRL_Editor_Demo_v2/blob/main/readme.md
- API/technical reference: https://github.com/DATAPACT/ODRL_Editor_Demo_v2/blob/main/readme.md
- Testing: https://github.com/DIPS-Tools/ODRL_Editor_Demo_v2/tree/main/Testing

### Demo and media

- Live demo: https://dips.soton.ac.uk/odrl-editor-demo/

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
