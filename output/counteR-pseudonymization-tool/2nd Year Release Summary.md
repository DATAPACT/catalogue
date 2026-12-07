## A Scalable Pseudonymization Service for Privacy-Preserving Data Processing

**CPS (CounteR Pseudonymization Tool) V.2** is now available. It helps data protection officers, privacy engineers and technical users to pseudonymise and depseudonymise sensitive data through a REST API backed by HashiCorp Vault. Users can encrypt and decrypt individual values, batches, CSV columns and PDF documents in which GDPR-relevant entities are detected automatically before tokenisation.

Many earlier encryption services only exposed simple string encrypt/decrypt operations. In this release, that restriction has been greatly lifted: the tool now supports structured CSV workflows, LLM-assisted PDF entity detection with local or cloud models, Keycloak/OIDC authentication aligned with the DataPACT ecosystem, and a dedicated audit trail that records who called which tool without storing personal content. Docker-based deployment and OpenAPI/Swagger documentation make the service straightforward to integrate and operate.

CPS centres on Vault Transit encryption, abstracted behind a Quarkus REST API so callers never handle encryption keys directly, while entity consistency and privacy-by-design remain first-class concerns for GDPR-aligned processing.

The tool is available to try live at [https://dp.assistcloud.net/cps](https://dp.assistcloud.net/cps). The API code is available [here](https://github.com/DATAPACT/counteR-pseudonymization-tool), and the frontend application [here](https://github.com/DATAPACT/cps-ui).

For more information please contact [ASSIST Software](https://assist-software.net/).

User documentation is available on the DataPACT portal at [https://dp.assistcloud.net/documentation](https://dp.assistcloud.net/documentation): search for the **CPS** tool and click **View documentation**. More documentation can be found [here](https://github.com/DATAPACT/counteR-pseudonymization-tool/tree/main/docs).

**Acknowledgement: The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)**
