# KubePipe user documentation

Version 0.2.0. This page points to the guides that match the current software. Use these instead of older notes that describe dry-run simulation or a legal GDPR certificate.

## Start here

1. Install and start the local stack: [catalogue install steps](README.md#how-to-install).
2. Open the UI at http://localhost:3000 and the API docs at http://127.0.0.1:8001/docs.
3. Confirm the version with `GET http://127.0.0.1:8001/api/v1/health/live`. The `version` field is `0.2.0`.

## Guides in this repository

| Topic | Document |
|---|---|
| End-user walkthrough | [User_guide.md](User_guide.md) |
| UI screens | [UI_GUIDE.md](UI_GUIDE.md) |
| Consent and ODRL, end to end | [CONSENT_AND_POLICY_WALKTHROUGH.md](CONSENT_AND_POLICY_WALKTHROUGH.md) |
| Consent-Manager client | [CONSENT_MANAGER.md](CONSENT_MANAGER.md) |
| ODRL engine client | [ODRL_POLICY_ENGINE.md](ODRL_POLICY_ENGINE.md) |
| Keycloak | [KEYCLOAK_INTEGRATION.md](KEYCLOAK_INTEGRATION.md) |
| Validation and compliance checks | [VALIDATION_AND_COMPLIANCE.md](VALIDATION_AND_COMPLIANCE.md) |
| Runtime adaptation | [RUNTIME_ADAPTATION.md](RUNTIME_ADAPTATION.md) |
| Service monitoring | [SERVICE_MONITORING.md](SERVICE_MONITORING.md) |
| Troubleshooting | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |

## What a user does

- Upload compiled Kubeflow YAML or an Argo workflow.
- Submit a run. KubePipe creates a consent request for that submission when enforcement is on.
- Ask the data owner to approve that request in Consent-Manager. KubePipe does not approve it.
- Open the run panel for the policy decision, consent identifier, and stored evidence.

A policy denial stops before cluster submission.

## External services

- ODRL: set `DATAPACT_POLICY_URL` to a DATAPACT ODRL-Engine. The URL is enough when that engine exposes its evaluate endpoints.
- Consent: set `DATAPACT_CONSENT_URL` and `DATAPACT_CONSENT_TOKEN`. Production does not use the Mongo fallback.

## Not in this release

There is no public demo video.
