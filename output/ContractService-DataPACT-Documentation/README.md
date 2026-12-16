# Contract Service

Powered by

[![UoSLOGO](./images/UniSouthampton.png)](https://dips.soton.ac.uk/#home)

## **General Description**

The Contract Service is a Python/FastAPI service for creating, storing and managing data sharing and consent-related contracts. It combines structured participant and policy information with natural-language contract text, stores contracts in MongoDB, and exposes APIs for retrieval, updates, signature recording and PDF download. The Negotiation Manager uses it to generate contracts from negotiated terms; the Consent Manager can use it for consent-related agreements.

The Y2 update introduces Keycloak authentication and user mapping, improves organisation and email handling, and updates deployment prefixes, ODRL translation and validity-period formatting.


## **Commercial Information**

| Organisation (s) | License Nature | License |
| --- | --- | --- |
| University of Southampton | Open Source | MIT Licence |

## **How To Install**

### Requirements

Python, Docker and Docker Compose. The service integrations are described in the [Technical Release](<2nd Year Technical Release.md>).

### Detailed Steps

Installation and usage instructions are available in the [User Documentation](<User documentation.md>).

## Expected KPIs

| What | How | Target |
| --- | --- | --- |
| Policy management expressiveness: represent data processing terms in machine-processable form | Aggregate and analyse a corpus of more than 100 data sharing/data processing agreements | Represent more than 15% of contractual clauses and privacy policies in an average agreement in machine-processable form |


Progress towards KPIs:

* 04/03/2026: Collected a corpus of data sharing agreements.
* 08/12/2026: Improved support for machine-processable contractual terms through updated ODRL translation and contract validity-period formatting, with Keycloak authentication and shared user mapping supporting integration with the Negotiation Manager and Consent Manager.
