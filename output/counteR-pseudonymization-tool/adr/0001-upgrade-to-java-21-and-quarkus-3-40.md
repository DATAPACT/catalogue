# ADR-0001: Upgrade the Encryption Service to Java 21 and Quarkus 3.40 LTS

**Status:** Proposed. Implemented on branch `feature/upgrade-java` (commits `3129bd4`, `d58946d`, `36b5ca3`); becomes *Accepted* when merged after the staging checks in [Action items](#action-items).
**Date:** 2026-11-21
**Deciders:** Maintainers of the WP6 Encryption Service. A data-protection / security reviewer should also sign off, because the change touches the audit trail, token validation and PDF/CSV pseudonymisation.
**Related:** [Upgrade plan and execution log](../upgrade-java21-quarkus-3.40/README.md) (detailed evidence, risk register, per-step results).

---

## Context

The service (`ro.assist.counter:encryption`) encrypts and pseudonymises personal data through HashiCorp Vault's transit engine, validates Keycloak tokens, writes a compliance audit trail, and calls an OpenAI-compatible LLM to detect entities in PDFs. About 3.3k lines of main code, 8 Quarkus extensions, Vault and PDFBox.

Before this change:

- **Quarkus 2.10.0.Final** on the `javax.*` namespace, with RESTEasy Reactive.
- **Java:** bytecode targeted Java 11 (class files major version 55) while the container ran JDK 17 on UBI 8. A second, duplicate compiler block asked for 16 and was silently overridden.
- **Tooling:** Maven wrapper 3.8.4, `quarkus-junit5`, a javax-era `resteasy-multipart-provider:4.7.7.Final`, PDFBox 2.0.29.

Forces at play:

1. **The project owner set the target: Java 21 and Quarkus 3.40.** The analysis below checked that this is a sound target rather than choosing it: 3.40 is a Long-Term-Support stream (3.27, 3.33 and 3.40 are LTS) and supports Java 17, 21 and 25.
2. **Java 21 cannot be adopted on Quarkus 2.10**, which predates Java 21 support, so the framework move has to come first or at the same time.
3. **The service handles personal data and parses untrusted uploads.** Staying on a 2022-era framework and PDF library means missing years of parser-robustness fixes; the cost of a regression in the audit trail or the pseudonymisation path is also high.
4. **The existing tests mock exactly the systems that this upgrade affects** (Vault, Keycloak, the LLM clients), so passing tests alone are weak evidence.
5. Quarkus 3 is a **major-version break**: `javax.*` → `jakarta.*`, the RESTEasy Reactive → Quarkus REST rename (compatibility relocations dropped in 3.16), a relocated test API (`@InjectMock` moved to `io.quarkus.test`; the old annotation was removed in 3.23), removed config keys (`quarkus.http.cors` in 3.28).
6. `4.0.0.CR1` was published on 2026-11-11, so Quarkus 4 exists but is not yet a final release.

## Decision

Move the service to **Quarkus 3.40.1.2 (3.40 LTS) on Java 21, on Jakarta EE 10**, in **one hop from 2.10**, delivered as **three separately revertable commits** on one branch:

| Commit | Content | Why separate |
|---|---|---|
| A `3129bd4` | Quarkus 2.10 → 3.40.1.2, `javax` → `jakarta`, artifact renames, test API changes, config fixes, Maven wrapper 3.9.16; **still compiled at Java 17** | A regression can be attributed to Quarkus, not to the JDK |
| B `d58946d` | `release` 17 → 21, Dockerfile on `ubi9/openjdk-21:1.24`, explicit UTF-8 for CSV reading, doc corrections | JDK-level effects isolated |
| C `36b5ca3` | PDFBox 2.0.29 → 2.0.37 | Thinnest test coverage, so it must be revertable on its own |

Stack decisions taken inside this change (alternatives in [Related stack decisions](#related-stack-decisions)): keep the REST layer on **Quarkus REST** (the renamed RESTEasy Reactive), keep **JSON-B**, take the **Vault extension 4.10.0** from the platform BOM, stay on **PDFBox 2.x**, move the images to **UBI 9**, and use the official **`quarkus update`** tool followed by hand review.

## Options Considered

### Option A: Stay on Quarkus 2.10 / JDK 17 (do nothing)
| Dimension | Assessment |
|---|---|
| Complexity | None now; the gap only grows |
| Cost | Zero now, rising for every later upgrade |
| Risk | Low short-term regression risk; growing exposure to unfixed framework and library issues |
| Supportability | Cannot run on Java 21; does not meet the stated target |

**Pros:** no change risk today. **Cons:** fails the requirement; every future migration guide to cross becomes longer; years of framework and PDF/OIDC/HTTP fixes are missed.

### Option B: Single hop to Quarkus 3.40 LTS + Java 21, layered commits (chosen)
| Dimension | Assessment |
|---|---|
| Complexity | Medium: 25 Java files converted by the update tool, about a dozen files edited by hand |
| Cost | All three commits were produced on one day (2026-11-21) including local build, test and image verification; staging verification is not included in that |
| Risk | Medium; concentrated in what tests cannot see (see Consequences) |
| Supportability | Best: an LTS stream, supported JDK, current libraries |

**Pros:** lands directly on final names (no double edits); the update tool's recipes (26 found for 2.10 → 3.40.1.2) apply cumulatively; one verification cycle; the layered commits recover most of the bisectability of option C. **Cons:** all breaking changes arrive at once; a failure cannot be pinned to a single Quarkus minor.

### Option C: Step through intermediate versions (2.16 → 3.0 → 3.20 LTS → 3.27 LTS → 3.33 LTS → 3.40)
| Dimension | Assessment |
|---|---|
| Complexity | High: five or six upgrade cycles |
| Cost | Several times option B (estimate); each hop needs its own baseline, build, test and review |
| Risk | Lower per hop, but renames and keys would be edited more than once |
| Supportability | Same end state as B |

**Pros:** each regression is pinned to one hop. **Cons:** the cost buys little for a service this small; intermediate states (for example `quarkus-resteasy-reactive` relocations that are gone from 3.16 on) are throw-away work.

### Option D: A different landing point
| Dimension | Assessment |
|---|---|
| Quarkus 3.27 or 3.33 LTS | Older LTS lines (their support windows started earlier than 3.40's); landing there would save no meaningful migration work. |
| Quarkus 4.0 (CR1) | Release candidate only; the migration to 4 has not been evaluated. |
| Java 17 on Quarkus 3.40 | Supported, but contradicts the target and forgoes Java 21 LTS. |
| Java 25 | Supported by 3.40, but not the target and not needed. |

**Rejected:** none of these improves on B for this service today. Quarkus 4 and a newer JDK remain open for later.

## Trade-off Analysis

- **B vs C (one hop vs stepwise).** The usual argument for stepping is attribution. Here attribution is recovered differently: a baseline taken first on the old stack (35/35 tests), commit A kept at Java 17, and A, B and C kept as separate commits. In exchange the team avoids five throw-away cycles. The cost is accepted; if `quarkus update` had failed on the 2.10 project the manual fallback list in the plan would have applied (it did not fail).
- **Take the tool's result vs trust the tests.** The update tool converted 25 Java files, renamed the artifacts, set `release` and added `argLine`, but did **not** remove the javax-era multipart library or `@MultipartForm`, fix `quarkus.http.cors` (CORS would have switched off silently), or use the target plugin versions. Review of the tool's diff was therefore mandatory, not optional.
- **Stability vs modernisation inside the change.** Wherever a choice existed, the change preferred the option that keeps externally visible behaviour identical (JSON-B output, PDFBox 2.x API, the lenient CSV decoding), and defers modernisation (see follow-ups). The price is some technical debt that is now written down rather than hidden.
- **Speed vs assurance.** The branch passes everything automated and a local boot, and the maintainer reports local encrypt, batch encrypt and their decrypts working. Real-system checks (staging with Keycloak and Vault) are still pending, so *Accepted* is withheld until they pass.

## Related stack decisions

| Topic | Chosen | Alternative | Why |
|---|---|---|---|
| REST layer | Quarkus REST (renamed RESTEasy Reactive) | RESTEasy Classic | The code already uses `@ServerRequestFilter`, `@ServerExceptionMapper` and `@RestForm`; Classic would mean rewriting the audit filter chain and the multipart binding. Old artifact names are no longer in the BOM, so the rename was forced either way. |
| Multipart | Drop `resteasy-multipart-provider` and `@MultipartForm`; rely on `@RestForm` beans | Keep the javax library | A javax RESTEasy 4 library cannot sit next to Jakarta REST 3.1. Quarkus REST binds the form beans without the annotation (its own `@MultipartForm` is deprecated for removal). Covered by `AuditTrailTest`. |
| JSON | Keep JSON-B (Yasson 3.0.5) | Switch to Jackson | The audit JSON lines and the LLM request body are contracts with other systems; switching serialiser risks silent drift. |
| Vault | `io.quarkiverse.vault:quarkus-vault` 4.10.0, BOM-managed | Pin an older extension | The calls the service makes exist unchanged (`encrypt/decrypt`, batch requests, `readSecret`); engines are now `@ApplicationScoped` classes, so `@InjectMock` still works. |
| PDF library | PDFBox **2.0.37** | PDFBox 3.0.x | 3.x needs a small but real API migration (`PDDocument.load` in 3 places, `PDType1Font` constants) and has no test net for diacritics. The 2.0.30–2.0.37 notes list parser-robustness fixes on paths this service uses (`PDFStreamParser`, embedded-file tree, text extraction); none is a CVE against PDFBox itself. |
| Container | `ubi9/openjdk-21:1.24`, same (non-`-runtime`) flavour | `ubi8`, or the `-runtime` image | UBI 9 is the Quarkus default since 3.19; the non-runtime flavour keeps `curl` for the compose healthcheck. Runs as uid 185; builds and passes all tests inside the image. |
| Build tooling | Maven wrapper 3.9.16 (type `source`), compiler plugin 3.15.0, surefire 3.5.6, `release` 21 | The wrapper's default `only-script` type | The script type bootstraps with `wget`/`curl`; the `source` type needs only Java, which matters on developer machines with an unusable `wget`. The plugin versions are the ones Quarkus 3.40.1 builds with. |
| Process | `quarkus update` (OpenRewrite) then hand review | Fully manual | See the trade-off above. |
| Not adopted now | Native image, the `quarkus` Maven packaging, virtual threads, records, Quarkus 4 | | Out of scope; each is its own change. |

## Consequences

**Easier**
- The service is on a supported LTS stream, current JUnit 6 / Mockito 5 / REST Assured 6, and a supported JDK; framework and PDF-parser fixes now flow in.
- Future upgrades start from a short distance: the next hop is 3.40 LTS to the next LTS or to Quarkus 4.
- Build and runtime are consistent: compiled for Java 21, running on Java 21 (before: compiled for 11, run on 17).

**Harder**
- **Every in-flight branch that touches Java sources will conflict.** 25 main and test Java files changed their imports (24 of them from `javax.*` to `jakarta.*`). Rebase is mechanical (the same replacement) but must be announced.
- Developers need JDK 21 and use `./mvnw` (Maven 3.9.x); the README now says so.
- `DeniedAccessAuditor` still depends on Quarkus-internal exception-mapper classes. They exist in 3.40.1 with compatible signatures, but they remain a fragile seam that each Quarkus upgrade must re-check.

**Accepted risks, not closed by this change**
- **Audit trail ordering.** On 2.10 security rejected a call before JAX-RS filters ran; that ordering was *not* re-examined on 3.40. The design does not depend on it (`AuditContext.markRecorded()` allows one event per call) and `AuditTrailTest` passes, and a local boot showed `401` plus one `DENIED` event.
- **Vault, Keycloak and the LLM clients have no automated coverage.** Manual checks exist; automating the LLM wire format and one Vault round trip is proposed as a follow-up.
- **PDF coverage is ASCII-only.** The PDF tests do not cover diacritics or `EntityLabelOverlay`, while PDFBox 2.0.3x changed text extraction (combining diacritics, rotated text). A real Romanian-diacritics PDF must be compared against the previous build before production.

**To revisit**
- Quarkus 4.0 once it is a final release; the next LTS after 3.40.
- PDFBox 3.x.
- Token-audience enforcement: the README says tokens carry `aud: encryption-service` but nothing enforces it; unchanged by this upgrade, so it is a separate decision.
- The unmaintained `src/main/docker/*` templates and the `native` profile (still referencing UBI 8 / Java 11 and a GraalVM-specific flag).

## Evidence

Verified on this branch (details and commands in the [execution log](../upgrade-java21-quarkus-3.40/README.md#execution-log)):

| Step | Result |
|---|---|
| Baseline: Quarkus 2.10, JDK 17, in a container | 35/35 tests |
| After A: Quarkus 3.40.1.2, JDK 21 locally and JDK 17 image | 35/35 tests; jar boots in 0.8 s; `401` + `X-Request-Id` + one `DENIED` audit event |
| CORS after fixing `quarkus.http.cors` | Preflight returns the full `Access-Control-*` set; other origins get 403; wildcard default behaves as on 2.10 |
| After B: `release=21`, `ubi9/openjdk-21` | 36/36 (one new UTF-8 regression test, which fails before its fix under an ISO-8859-1 default charset); class files major version 65 |
| After C: PDFBox 2.0.37 | 36/36 locally and in the image; first run rebuilt PDFBox's font cache once (4 s), then 0.2 s again |

Reported by the maintainer, not re-run by the author of this record: local encrypt, batch encrypt and their decrypts (after commit B), and a general "tested" after the PDFBox commit. The scope of that last test was not recorded, so it is not counted as the diacritics-PDF check in the action items.

**Not verified:** staging with real Keycloak tokens (expired, wrong role), `GET /key` as admin and non-admin, the secondary (cloud) LLM route, the OpenAPI document compared with the old build, `docker compose` with the new image, the `native` profile, the ordering point above. `application.yml` was reviewed from text pasted by the maintainer, and the deployed environment variables were never seen.

## Action Items

1. [ ] Open the pull request `feature/upgrade-java` → `main` (3 commits, 0 behind `main`) and announce the `javax` → `jakarta` rebase impact to anyone with open branches.
2. [ ] Run the remaining checks on staging (list under *Not verified*), with the real Keycloak and Vault.
3. [ ] Before the first deploy, record the digest of the image now in production as the rollback target; `docker-compose.yml` uses the mutable `:latest` tag.
4. [ ] Run a real PDF with Romanian diacritics through `/transit/encrypt/pdf` and `/transit/decrypt/pdf` on the new build and the previous one, and compare.
5. [ ] Confirm that any CI job outside Docker (CodeQL, for example) uses JDK 21; the workflows are no longer in this repository.
6. [ ] Decide: delete or update the `src/main/docker/*` templates and the `native` profile; enforce token audience or correct the README.
7. [ ] Follow-ups proposed as separate tasks: reject malformed (non-UTF-8) CSV input instead of returning clear text; add automated LLM wire-format and Vault integration tests (gated so `docker build` still passes).
8. [ ] When items 1–4 are done and the PR is merged: set this ADR's status to *Accepted*.
