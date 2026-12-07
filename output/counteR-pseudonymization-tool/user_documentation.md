# User Documentation

The main documentation for the CounteR Pseudonymization Tool (CPS) is linked below:

* Hosted user documentation on the DataPACT portal [here](https://dp.assistcloud.net/documentation) — open the page, search for the **CPS** tool, then click **View documentation**

* General tool overview, architecture and installation notes [here](./README.md)

* API README with Vault setup, Keycloak/OIDC authentication, audit logging and PDF/LLM configuration [here](../README.md)

* Logging and audit trail reference [here](./logging-audit.md)

* Azure / Docker deployment guide [here](../deployment/README.md)

* Frontend application repository (cps-ui) [here](https://github.com/DATAPACT/cps-ui)

* Live demo [here](https://dp.assistcloud.net/cps)

* 2nd Year Release Summary [here](./2nd%20Year%20Release%20Summary.md)

* 2nd Year Technical Release [here](./2nd%20Year%20Technical%20Release.md)

## Quick start (UI)

1. Open the live demo: [https://dp.assistcloud.net/cps](https://dp.assistcloud.net/cps)
2. Sign in with Keycloak using your DataPACT credentials.
3. Choose **Encrypt** or **Decrypt**.
4. Upload a CSV file (click or drag and drop).
5. Enter the **cell values** to process (not column headers). Add further values with **+ Add new item**.
   - **Encrypt:** plaintext values from the CSV (for example `Alice`, `Bob`).
   - **Decrypt:** the Vault tokens from the encrypted CSV (for example `vault:v1:…`). Use the file produced by encrypt.
6. Click **Submit**, review the CSV preview, then download the result if needed.

API users can call the REST endpoints directly (see the [API README](../README.md) and Swagger UI when the service is running). Protected `/transit/*` calls require a Keycloak access token.

## Screenshots

### Sign in

![CPS sign-in](./images/cps-signin.png)

![CPS Keycloak login](./images/cps-login.png)

### Encrypt CSV

Upload a CSV, enter the plaintext values to encrypt, and submit:

![CPS UI in the DataPACT portal](./images/cps-ui.png)

### CSV preview (encrypt)

After encrypt, listed values are replaced with Vault tokens; other cells stay unchanged:

![CPS CSV preview after encrypt](./images/cps-csv-preview.png)

### Decrypt CSV

Switch to **Decrypt**, upload the encrypted CSV, and enter the Vault tokens to restore:

![CPS decrypt form with encrypted CSV](./images/cps-decrypt.png)

### CSV preview (decrypt)

After decrypt, the tokens are restored to the original plaintext values:

![CPS CSV preview after decrypt](./images/cps-csv-preview-decrypt.png)

### Architecture overview

![CPS architecture](./images/cps-architecture.jpeg)
