# Negotiation Manager

Powered by

[![UoSLOGO](./images/UniSouthampton.png)](https://dips.soton.ac.uk/#home)

## **General Description**

The Negotiation Manager provides a web interface and APIs for negotiating data sharing agreements. Its negotiation workflow is based on the IDSA Contract Negotiation Protocol and supports ODRL policies, dataset metadata and natural-language clauses. Integration with the Contract Service enables contract generation and retrieval from negotiated terms.

The Y2 update integrates Keycloak authentication and user mapping, refreshes the login interface, improves project-prefix and CSRF handling, and supports accounts with both Consumer and Provider roles.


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
| Engagement and satisfaction with negotiation support | Questionnaire for pilots that integrated or tested the tool | At least 5/7 on a Likert satisfaction scale |


Progress towards KPIs:

* 04/03/2026: Minor interface improvements.
* 08/12/2026: Improved negotiation usability through Keycloak sign-in, a refreshed login interface, clearer action feedback and support for accounts with both Consumer and Provider roles.
