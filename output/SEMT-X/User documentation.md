# SemT-X – User documentation (v2.0.0)

The full SemT-X documentation is online at **[https://i2tunimib.github.io/I2T-docs/](https://i2tunimib.github.io/I2T-docs/)**. This page links to the most relevant sections and summarises the features introduced in v2.0.0.

## User guide (SemT-UI)

| Topic | Link |
| ----- | ---- |
| Introduction | [User manual – introduction](https://i2tunimib.github.io/I2T-docs/user-manual/introduction/) |
| Running SemT-X | [Running](https://i2tunimib.github.io/I2T-docs/user-manual/running/) |
| Creating a project (datasets and tables) | [Starting a project](https://i2tunimib.github.io/I2T-docs/user-manual/starting-project/) |
| Sharing datasets and tables (owner/editor/viewer) | [Managing permissions](https://i2tunimib.github.io/I2T-docs/user-manual/managing-permissions/) |
| Reconciliation (entity linking) | [Reconciliation](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/reconciliation/introduction/) |
| Extension and modification | [Extension](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/extension/), [Modification](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/modification/) |
| Schema annotation | [Manual](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/schema-annotation/manual-schema-annotation/), [Automatic](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/schema-annotation/automatic-schema-annotation/) |
| GDPR compliance checks | [Compliance operations](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/compliance/), [Compliance services](https://i2tunimib.github.io/I2T-docs/user-manual/discover-services/compliance/) |
| Generative AI services | [Generative AI](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/generative-ai/) |
| Exporting tables, schema reports and pipelines | [Export](https://i2tunimib.github.io/I2T-docs/user-manual/exploring-interface/toolbar/export/) |
| Known issues | [Known bugs](https://i2tunimib.github.io/I2T-docs/user-manual/known-bugs/) |
| Videos and papers | [Resources](https://i2tunimib.github.io/I2T-docs/user-manual/resources/) |

## New in v2.0.0

- **New services**: LLM-based modifier and Wikidata reconciler, regular-expression modifier, in-place pseudonymisation, named-entity recognition text annotator, OpenStreetMap/OSRM routing and coordinate truncation. Each service is described in the service discovery pages of the online documentation.
- **Compliance checks (demo)**: open a table and open the **Compliance Assessment** panel, then choose a compliance service. Compliance services are pluggable, so an installation can offer its own. The included **GDPR** service is a **demo implementation**. It labels columns with Data Privacy Vocabulary categories and suggests actions. Results are LLM-assisted, are not guaranteed, are not legal advice, and must be reviewed by a qualified person. See [Compliance operations](https://i2tunimib.github.io/I2T-docs/user-manual/enrichment-operations/compliance/).
- **Pipeline visualization and editing**: open the dependencies panel of a table to see the enrichment pipeline as a graph of operations. From there you can redo a step, delete a step, restore an earlier state and recompute the steps that depend on it.
- **Sharing**: give other users viewer or editor access to a dataset or table. See [Managing permissions](https://i2tunimib.github.io/I2T-docs/user-manual/managing-permissions/).

## Programmatic access and pipelines

- SemT-Py (Python library): [https://github.com/I2Tunimib/I2T-library](https://github.com/I2Tunimib/I2T-library)
- Pipeline export: SemT-backend turns the operations applied to a table into a Python script or Jupyter notebook (see [Export](https://i2tunimib.github.io/I2T-docs/user-manual/exploring-interface/toolbar/export/))
- REST API: Swagger UI at `<backend-url>/api/docs`, [routes overview](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/api-specifications/routes-overview/), [REST API](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/rest-api/)

## Operator and developer guide

- [Deployment](https://i2tunimib.github.io/I2T-docs/technical-manual/deploy/)
- [Backend configuration](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/config/)
- [Permission model](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/permissions/)
- [Log system](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/log-system/)
- [Adding a new service](https://i2tunimib.github.io/I2T-docs/technical-manual/backend/adding-new-category/introduction/)
- Installation summary and upgrade notes: [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md)

## Video tutorials

- Introduction: [https://www.youtube.com/watch?v=vl11KucxCT0](https://www.youtube.com/watch?v=vl11KucxCT0)
- Tutorial: [https://www.youtube.com/watch?v=XMfRQueX48M](https://www.youtube.com/watch?v=XMfRQueX48M)
- GDPR compliance: [https://www.youtube.com/watch?v=ZqcuemO53bA](https://www.youtube.com/watch?v=ZqcuemO53bA)
- Entity matching revision: [https://www.youtube.com/watch?v=4gUQJE8cHVQ](https://www.youtube.com/watch?v=4gUQJE8cHVQ)
- Enrichment pipeline generation: [https://www.youtube.com/watch?v=IcpzVJ6Nm7I](https://www.youtube.com/watch?v=IcpzVJ6Nm7I)
