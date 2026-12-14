# Upgrade plan: Java 21 + Quarkus 3.40 LTS

| | |
|---|---|
| **Service** | `ro.assist.counter:encryption` — CounteR Encryption Service (WP6) |
| **Status** | **Implemented** on branch `feature/upgrade-java`, commits A–C (`3129bd4` Quarkus 3.40 + Jakarta, `d58946d` Java 21, `36b5ca3` PDFBox 2.0.37). Local build, tests and Docker image verified; real-system checks (§8.2), staging and rollout are still open. See the [execution log](#execution-log). |
| **Prepared** | 2026-11-21 |
| **Decision record** | [ADR-0001](../adr/0001-upgrade-to-java-21-and-quarkus-3-40.md) — why this target, approach and stack choices |
| **From → to** | Quarkus `2.10.0.Final` → **`3.40.1.2`** (3.40 LTS) · bytecode Java 11, container JDK 17 → **Java 21** |
| **Effort** | ≈ 3–5 working days for one engineer including staging verification. The mechanical part is ≈ ½–1 day. |
| **Overall risk** | **Medium.** The code base is small, but the existing tests are weakest exactly where this upgrade bites: Vault, OIDC, the LLM REST clients and configuration. |

---

## 1. Summary

- This is a **major-version migration** (Quarkus 2 → 3). It brings every breaking change of 3.0 – 3.40 at once: the `javax.*` → `jakarta.*` move, the "RESTEasy Reactive" → "Quarkus REST" extension rename, removal of the compatibility layers, new test-framework APIs (`@InjectMock`, JUnit 6, Mockito 5), and a new major version of the Vault extension.
- The service is small — 49 main + 11 test Java files (≈ 4.4k LOC), 8 Quarkus extensions, Vault and PDFBox — so the mechanical part is cheap: 22 main and 2 test files touch `javax.*`, and the official `quarkus update` tool automates most of that.
- The **real risk is behaviour the unit tests cannot see.** Vault, Keycloak, the LLM REST clients and the whole `application.yml` are mocked, disabled or not exercised in tests (see [§8](#8-phase-4--verification)). This plan therefore starts by capturing a baseline and ends with checks against real Vault/Keycloak.
- **`application.yml` has been reviewed key by key ([§5.2](#52-what-the-tool-will-not-do--manual-changes)): only two edits are required.** `cors: ~: true` uses a key that Quarkus removed in 3.28, so CORS would **silently switch off** (the service still boots and `curl`/Swagger still work, but browsers calling from the UI are blocked), and `AUDIT: enable:` is deprecated for removal. Everything else carries over.
- **Ordering:** Java 21 cannot go first, because Quarkus 2.10 predates Java 21 support. Quarkus 3.40 runs on Java 17, 21 and 25, so the plan moves Quarkus first (compiled at release 17), then Java 21, in separate commits. A staging regression can then be attributed to one or the other.
- **Why 3.40:** it is an LTS stream (3.27, 3.33 and 3.40 are LTS). `4.0.0.CR1` was published on 2026-11-11; evaluating Quarkus 4 is out of scope.
- **Decisions needed before starting:** see [§12](#12-decisions-needed).

## 2. Current state → target state

| Area | Today | Target | Notes |
|---|---|---|---|
| Quarkus | `2.10.0.Final` (`io.quarkus.platform:quarkus-bom`) | `3.40.1.2` | Latest platform build of the 3.40 stream at time of writing (core `3.40.1` respin). Re-check on the day. |
| Java (compile) | `maven.compiler.release=11` — compiled classes are major version 55. A second, duplicate `maven-compiler-plugin` block asks for `source/target 16` but loses to `release`. | `21` | See [pom.xml](../../pom.xml). |
| Java (runtime) | `ubi8/openjdk-17:1.13` ([Dockerfile](../../Dockerfile)) | `ubi9/openjdk-21:1.24` | `1.24` is the newest plain tag in the Red Hat registry (`1.25` does not exist yet). UBI 8 → 9 is the Quarkus default since 3.19. |
| Namespace | `javax.ws.rs / inject / enterprise / json.bind / annotation` | `jakarta.*` (EE 10: JAX-RS 3.1, CDI 4.1, JSON-B 3.0, Yasson 3.0.5) | |
| REST server | `quarkus-resteasy-reactive`, `-jsonb` | `quarkus-rest`, `quarkus-rest-jsonb` | Old names are **not in the 3.40 BOM** any more (relocations dropped in 3.16) — build fails without the rename. |
| REST client | `quarkus-rest-client-reactive-jsonb` | `quarkus-rest-client-jsonb` | Same reason. |
| Multipart | `org.jboss.resteasy:resteasy-multipart-provider:4.7.7.Final` (javax RESTEasy 4) + its `@MultipartForm` annotation | removed | Quarkus REST binds POJOs with `@RestForm` fields without any annotation. |
| Vault | `io.quarkiverse.vault:quarkus-vault` (2.10-era, BOM-managed) | `4.10.0` (BOM-managed) | API calls used by the service are unchanged ([§9 R2](#9-risk-register)). |
| Tests | `quarkus-junit5`, `quarkus-junit5-mockito`, `io.quarkus.test.junit.mockito.InjectMock` | `quarkus-junit` (JUnit 6), `quarkus-junit-mockito` (Mockito 5.21, inline), `io.quarkus.test.InjectMock`, REST Assured 6.0.1 | The old `InjectMock` was **removed** in 3.23. |
| Maven | wrapper `3.8.4`; compiler plugin `3.8.1`; surefire `3.0.0-M5` | wrapper `3.9.16`; compiler `3.15.0`; surefire `3.5.6` | Maven ≥ 3.9.0 is what Quarkus 3.40 builds with; the plugin versions are the ones Quarkus 3.40.1 itself uses. |
| PDFBox | `2.0.29` (explicit, not BOM-managed) | `2.0.37` (latest 2.0.x) | Stay on 2.x. PDFBox 3 is a separate follow-up ([§11](#11-out-of-scope-follow-ups-and-observations)). |

## 3. Strategy and phases

**One branch, three reviewable commits, gated by a baseline.** A single hop from 2.10 straight to 3.40 is recommended over stepping through intermediate versions: the `quarkus update` recipes are maintained for the releases between 3.0 and 3.39 that needed them and are applied cumulatively, intermediate stops would each need a full verification cycle, and landing directly on the final names avoids touching the same lines twice. If `quarkus update` cannot process the 2.10 project, every step it would have done is listed in [§5](#5-phase-1--quarkus-340--jakarta-commit-a) and can be done by hand.

| Phase | Goal | Output | Gate to leave the phase |
|---|---|---|---|
| 0 | Baseline | Branch + captured "before" artefacts | Baseline recorded; test bench (Vault, Keycloak, stub LLM) ready |
| 1 | Quarkus 3.40 + Jakarta (still `release=17`) | **Commit A** | `./mvnw clean verify` green on JDK 21; app boots with real config and no "unrecognized configuration key" warnings |
| 2 | Java 21 | **Commit B** | Tests green; image builds on `ubi9/openjdk-21`; healthcheck passes |
| 3 | Dependency & documentation hygiene | **Commit C** | PDF tests green; docs no longer mention Quarkus 2.10 |
| 4 | Verification against real systems | Filled-in checklist ([§8](#8-phase-4--verification)) | All checks pass; diffs vs baseline explained |
| 5 | Rollout | Staging → production | Rollback target recorded before the first deploy |

Optional but recommended if a staging cycle is cheap: deploy **commit A** (on a JDK 17 image) to staging first, let it soak, then deploy **commit B**. If not, release A+B together.

## 4. Phase 0 — Baseline (before touching code)

Work on a dedicated branch (this repository's upgrade work lives on `feature/upgrade-java`).

- [ ] **Test baseline on the current stack.** Run the suite on JDK 17. The simplest reproducible way is `docker build -t encryption-service:baseline .`, because the [Dockerfile](../../Dockerfile) runs `./mvnw package` (tests included) on `ubi8/openjdk-17`. There are 9 test classes with 35 `@Test` methods. Do not rely on `target/surefire-reports`: it is stale (it still lists tests that no longer exist), so run the suite fresh and record the result.
- [ ] **Capture "before" artefacts** (keep them outside git or attach them to the PR):
  1. `GET /q/openapi` (and check that Swagger UI loads);
  2. one audit-log line for each outcome — success (200), invalid input (400), no token (401), non-admin `GET /key` (403), and PDF encrypt with `isLocalLlm=true` and `=false`;
  3. the exact HTTP request the service sends to the LLM for one batch (use a stub, see §8);
  4. startup time, RSS after the first PDF, and image size;
  5. the status of `GET /q/health`. *The pom has no `quarkus-smallrye-health`, yet [docker-compose.yml](../../docker-compose.yml), [nginx.conf](../../deployment/nginx.conf) and [healthcheck.sh](../../deployment/healthcheck.sh) call it. Know today's answer before you change anything.*
  6. the response headers of a CORS preflight, for example `curl -i -X OPTIONS -H 'Origin: <UI origin>' -H 'Access-Control-Request-Method: POST' -H 'Access-Control-Request-Headers: authorization,content-type' <service>/transit/encrypt`. `application.yml` contains a CORS setting that Quarkus 3.40 no longer reads (§5.2), so this is the only way to notice the regression: `curl` calls and Swagger UI work either way.
- [ ] **Stand up the test bench now** so before/after are comparable: a Vault dev container (recipe in the root [README](../../README.md#vault-docker-image-configuration)), a Keycloak realm with the `encryption-service` client, and a stub LLM endpoint.
- [ ] Record the currently deployed image **digest** — it is the rollback target ([§10](#10-phase-5--rollout-and-rollback)).

## 5. Phase 1 — Quarkus 3.40 + Jakarta (commit A)

Keep `maven.compiler.release` at **17** in this commit and keep the Docker base image on JDK 17 (`ubi9/openjdk-17`). Run builds locally on JDK 21; that is fine.

### 5.1 Let the tool do the mechanical part

```bash
# 1. Quarkus 3.x build tooling needs Maven 3.9+. Keep the "source" wrapper type (see note below).
./mvnw wrapper:wrapper -Dmaven=3.9.16 -Dtype=source

# 2. Official OpenRewrite-based update (javax→jakarta, artifact renames, config renames, ...).
#    -Drewrite=true applies the recipes; without it the goal stops at an interactive prompt.
./mvnw io.quarkus.platform:quarkus-maven-plugin:3.40.1.2:update -N -Dstream=3.40 -Drewrite=true

# 3. Review every change
git diff
```

(The Quarkus CLI equivalent is `quarkus update --stream=3.40`.) *Wrapper note:* the plugin's default type (`only-script`) downloads Maven with `wget`/`curl`, while the existing `source` type needs only Java. On a machine whose `wget` is unusable (for example an x86_64 `/usr/local/bin/wget` on an Apple-silicon Mac without Rosetta) the script type cannot bootstrap, so keep `source`; if an old wrapper still trips over a broken `wget`, run with a `PATH` that omits it. Afterwards make sure `quarkus.platform.version` ends at `3.40.1.2` and that no `javax.` is left:

```bash
grep -rn "javax\." src --include=*.java      # expected: no output
```

A plain find/replace would also work in this repository: the only `javax.*` packages in use are EE ones (mapping in [Appendix A](#appendix-a--javax--jakarta-mapping)); no JDK `javax.*` package (`javax.crypto`, `javax.net.ssl`, …) is used.

### 5.2 What the tool will not do — manual changes

**[pom.xml](../../pom.xml)**

| Change | From → to |
|---|---|
| Platform version | `2.10.0.Final` → `3.40.1.2` |
| Server REST | `quarkus-resteasy-reactive` → `quarkus-rest` |
| JSON-B (server) | `quarkus-resteasy-reactive-jsonb` → `quarkus-rest-jsonb` |
| REST client | `quarkus-rest-client-reactive-jsonb` → `quarkus-rest-client-jsonb` |
| Test deps | `quarkus-junit5` → `quarkus-junit`; `quarkus-junit5-mockito` → `quarkus-junit-mockito` |
| Multipart | **delete** `org.jboss.resteasy:resteasy-multipart-provider:4.7.7.Final` (javax RESTEasy 4 must not sit next to Jakarta REST) |
| Compiler | delete the duplicate `maven-compiler-plugin` block (`source/target 16`); `maven.compiler.release=17` for now |
| Plugin versions | compiler `3.8.1` → `3.15.0`, surefire `3.0.0-M5` → `3.5.6`; add `<argLine>@{argLine}</argLine>` to the surefire config (Quarkus 3.31+ injects JVM arguments through it) |
| Native profile | `quarkus.package.type=native` → `quarkus.native.enabled=true`; `-H:+RemoveSaturatedTypeFlows` is a GraalVM-version-specific flag, drop it unless you can prove it is still accepted — **or delete the profile** ([decision 1](#12-decisions-needed)) |
| Housekeeping | delete the commented-out `quarkus-resteasy-multipart` block; `pdfbox` stays explicit (not BOM-managed) |

**Java sources**

| File(s) | Change |
|---|---|
| [TransitController](../../src/main/java/ro/assist/datapact/encryption/controller/TransitController.java), [PdfController](../../src/main/java/ro/assist/datapact/encryption/controller/PdfController.java) | Remove `import org.jboss.resteasy.annotations.providers.multipart.MultipartForm` and the 4 `@MultipartForm` parameter annotations. The form beans ([EncryptCsvForm](../../src/main/java/ro/assist/datapact/encryption/dto/EncryptCsvForm.java), [DecryptCsvForm](../../src/main/java/ro/assist/datapact/encryption/dto/DecryptCsvForm.java), [PseudonymizePdfForm](../../src/main/java/ro/assist/datapact/encryption/models/PseudonymizePdfForm.java)) already use `@RestForm`/`@PartType`, and Quarkus REST binds them without a parameter annotation (its own `@MultipartForm` is deprecated for removal for exactly that reason). Keep `@Consumes(MULTIPART_FORM_DATA)`. |
| Tests: [SecurityTest](../../src/test/java/ro/assist/datapact/encryption/controller/SecurityTest.java), [AuditTrailTest](../../src/test/java/ro/assist/datapact/encryption/audit/AuditTrailTest.java), [AuditLogFileTest](../../src/test/java/ro/assist/datapact/encryption/audit/AuditLogFileTest.java) | `io.quarkus.test.junit.mockito.InjectMock` → `io.quarkus.test.InjectMock`. `AuditTrailTest` also uses `jakarta.inject.Inject`; `AuditLogFileTest` uses `jakarta.json.*` (→ `jakarta.json.*`). |
| [AuditLogFileTestProfile](../../src/test/java/ro/assist/datapact/encryption/audit/AuditLogFileTestProfile.java) | `quarkus.log.handler.file."AUDIT".enable` → `.enabled` (the 3.26 guide keeps the old key as a deprecated alias; rename it anyway). |
| [DeniedAccessAuditor](../../src/main/java/ro/assist/datapact/encryption/audit/DeniedAccessAuditor.java) | No change expected. It instantiates Quarkus-**internal** classes (`io.quarkus.resteasy.reactive.server.runtime.exceptionmappers.UnauthorizedExceptionMapper` / `ForbiddenExceptionMapper`). Checked against the 3.40.1 sources: both still exist with compatible signatures (`handle(RoutingContext)` → `Uni<Response>`; `toResponse(ForbiddenException)`), and the mapper priorities (ours `USER`=5000 vs Quarkus `USER+1`) are unchanged. Re-read its Javadoc afterwards, which describes Quarkus 2.10 ordering ([R1](#9-risk-register)). |

**Configuration — `src/main/resources/application.yml` (reviewed)**

Every key in the file was checked against the Quarkus 3.40.1 config classes, and against 2.10.0.Final wherever a default could have changed. Result: **two edits are required; everything else carries over unchanged.**

*Required edit 1 — CORS (silent failure).*

```yaml
# before                                  # after
    cors:                                     cors:
      ~: true                                   enabled: true
      origins: ${CORS_ORIGINS:*}                origins: ${CORS_ORIGINS:*}
```

The plain boolean `quarkus.http.cors` (written `~: true` in YAML) was deprecated in 3.19 and **removed in 3.28**. In 3.40.1 `CORSConfig.enabled` defaults to `false` and nothing reads the old key, so the service would still boot and every `curl` or Swagger call would work, while browsers calling from the UI origin would be blocked. Only the CORS preflight check (Phase 0 item 6, §8.2) notices it. The other CORS keys (`origins`, `methods`, `headers`, `exposed-headers`) are unchanged.

*Required edit 2 — audit file handler.*

```yaml
        AUDIT:
          enable: ${AUDIT_LOG_FILE_ENABLED:true}      →      enabled: ${AUDIT_LOG_FILE_ENABLED:true}
```

In 3.40.1 `enable` still exists but is `@Deprecated(since = "3.26", forRemoval = true)`. It works today; this handler is the audit trail, so do not leave it on a removal path. Make the same change in `AuditLogFileTestProfile`.

*Reviewed, no change needed.*

| Key(s) in the file | Verdict |
|---|---|
| `quarkus.oidc.*` (`auth-server-url`, `client-id`, `credentials.secret`, `application-type: service`) | Keys unchanged. Test with real tokens ([R3](#9-risk-register)). No `token.audience` is set, see the observation in [§11](#11-out-of-scope-follow-ups-and-observations). |
| `quarkus.http.port`, `test-port`, `record-request-start-time`, `limits.max-body-size`, `body.handle-file-uploads` | Unchanged. `test-port` is never read through `System.getProperty` in `src`, so the 3.31 change to that does not apply. |
| `quarkus.http.access-log.{enabled,pattern,exclude-pattern}` | Unchanged; `AuditLogFileTest` exercises them. |
| `quarkus.log.level`, `console.format`, `category."…"`, `handlers: AUDIT`, `handler.file.AUDIT.{path,format,rotation.*}` | Unchanged. `rotation.file-suffix`, `max-file-size` and `max-backup-index` exist in 3.40.1. |
| `quarkus.smallrye-openapi.security-scheme: jwt` | Still valid (applies to the default OpenAPI document). |
| `quarkus.vault.url`, `authentication.userpass.*` | Unchanged in Vault 4.10.0. |
| `quarkus.rest-client.llm-primary.url`, `llm-secondary.url` | Already the right shape for the renamed client stack. |
| `counter.vault.*`, `llm.*` (`@ConfigMapping`) | Owned by the application, unaffected. |
| `"%test"` override of the AUDIT path | Unchanged. |

*Not present in the file, so no action:* `quarkus.resteasy-reactive.*`, `quarkus.rest-client-reactive.*`, `quarkus.package.*` (only the Dockerfile passes a package flag, see §6), `quarkus.native.*`, `quarkus.http.host` (so the 3.38 `Host`-header validation does not apply), TLS settings, Dev Services flags, health.

*Dev Services are not a concern:* `quarkus.vault.url` always expands to a non-empty value (it has a default) and the tests override `quarkus.oidc.auth-server-url`, so neither the Vault nor the Keycloak Dev Service starts. `KEYCLOAK_URL`, `KEYCLOAK_REALM` and `KEYCLOAK_CLIENT_ID` have no defaults, so the app (and `quarkus:dev`) still fails at startup without them, as it does today.

*One new default to know:* 3.x adds `quarkus.http.limits.max-form-fields` (256). The forms here have two fields.

**Verification inside this phase**

```bash
./mvnw clean verify                                   # JDK 21
java -jar target/quarkus-app/quarkus-run.jar          # with the real env vars exported
```

Read the start-up log for `Unrecognized configuration key` warnings. After the two edits above there should be none; any that remain is a key this review missed (for example one that comes from an environment variable or a `-D` flag in the deployment).

## 6. Phase 2 — Java 21 (commit B)

- [ ] `maven.compiler.release` → **21**.
- [ ] [Dockerfile](../../Dockerfile): both stages → `registry.access.redhat.com/ubi9/openjdk-21:1.24`. Keep the same image flavour as today (non-`-runtime`) so `curl` for the compose healthcheck stays available — **verify `curl` exists in the new image**. `USER 185`, `LANG=en_US.UTF-8` and the `/opt/code/logs` ownership carry over unchanged. Change `-Dquarkus.package.type=fast-jar` to `-Dquarkus.package.jar.type=fast-jar`, or drop it (`fast-jar` is the default). The 3.10 guide keeps the old name working with a warning, but rename rather than rely on that.
- [ ] [src/main/docker/*](../../src/main/docker) templates still reference `ubi8/openjdk-11`, `ubi8/ubi-minimal:8.5` etc. Update or delete — [decision 1](#12-decisions-needed).
- [ ] **Charset hardening** in [TransitEncryptionService](../../src/main/java/ro/assist/datapact/encryption/service/TransitEncryptionService.java): both CSV methods used `new FileReader(file)`, i.e. the platform default charset. From JDK 18 (JEP 400) the default is UTF-8 on every platform. Production is unaffected (the image sets `LANG=en_US.UTF-8`), but a developer machine or CI with another default charset would read the CSV differently, and the data contains Romanian names and addresses. Make it explicit with `new FileReader(file, StandardCharsets.UTF_8)`. *Not* `Files.newBufferedReader(…)`: that one throws on malformed bytes, while `FileReader` substitutes them, so this keeps today's production behaviour exactly (see the observation in §11).
- [ ] Every other place that builds the code needs JDK 21: IDE project SDK, local `JAVA_HOME`, and any CI/CodeQL job. The GitHub workflows were deleted from this repository (see `git log -- .github/workflows`); the last `build.yml` in history only ran `docker build` on the root Dockerfile, so check where CI lives today. Use `./mvnw`, not a global `mvn`.
- [x] JVM agent warnings on 21: none observed. The Quarkus Maven plugin sets the test JVM's `argLine` itself (including `-XX:+EnableDynamicAgentLoading`), so no change is needed. It also means a `-DargLine=…` on the command line does **not** reach the tests; use `JAVA_TOOL_OPTIONS` to change JVM settings for a test run.
- [ ] Do **not** adopt Java 21 language/runtime features (records, virtual threads, …) in this commit.

## 7. Phase 3 — Dependencies and documentation hygiene (commit C)

- [x] PDFBox `2.0.29` → `2.0.37` (commit C). Eight 2.0.x patch releases exist in between and the service parses **untrusted uploads**, so take them. Gate: `PdfContentReplacerTest`, `PdfRoundTripTest`, plus the manual PDF checks in §8. Release-note findings are in the execution log.
- [x] [README.md](../../README.md): JDK 21 + Maven wrapper requirement and the stale file name — done in commit B.
- [x] [docs/logging-audit.md](../logging-audit.md): the "verified with Quarkus 2.10" statements were reworded to say what was observed on 2.10 and what was re-checked on 3.40 — done in commit B. The security-before-filters ordering and the `quarkus-logging-json` interaction were **not** re-verified on 3.40 and are documented as such.
- [x] Javadoc in `DeniedAccessAuditor` and `AuditedRoutes` reworded the same way — done in commit B (`AuditFilter` did not cite 2.10).

## 8. Phase 4 — Verification

### 8.1 Automated gate

`./mvnw clean verify` on JDK 21, then `docker build` of the final [Dockerfile](../../Dockerfile) (the build runs the tests inside the new base image, which also exercises PDFBox there). The 9 existing test classes cover the audit trail (`AuditTrailTest`, 11 tests — one audit event per call incl. 401/403, multipart binding for CSV/PDF encrypt), the security gate (`SecurityTest`), the audit file sink, PDF/CSV logic and PII detection.

### 8.2 What the tests do **not** prove — gap-closing checks

| Gap (why tests are blind) | Check | Pass criteria |
|---|---|---|
| **Vault** — `VaultTransitSecretEngine` / `VaultKVSecretEngine` are mocked everywhere | Run against the Vault dev container from the README: `/transit/encrypt`, `/decrypt`, `/encrypt/batch`, `/decrypt/batch`, CSV round-trip, PDF round-trip, `GET /key` as admin. Keep the service up past one Vault token renewal if the TTL allows. | Round-trips return the original data; tokens look like `vault:v1:…`; no auth errors in the log |
| **Keycloak/OIDC** — the tenant is disabled in tests and `@TestSecurity` bypasses validation | Real tokens: valid; expired; wrong audience; missing `admin` role on `/key`; no token | 200 / 401 / 401 / 403 / 401; audit events exactly as in the baseline; `X-Request-Id` behaviour as documented in the README |
| **LLM REST clients** — never touched by a test | Point `quarkus.rest-client.llm-primary.url` and `llm-secondary.url` at a stub; encrypt a PDF with `isLocalLlm=true` and `false` | Path `/v1/chat/completions`; `Authorization: Bearer` present **only** when the key is set; request JSON **identical to the baseline capture**; timeouts unchanged |
| **JSON-B** moves from Yasson 1.x to 3.0.5 | Byte-compare the audit lines, `/transit/*` responses and the LLM request against the baseline | Same field names, order, types and null handling (SIEM parsing and the LLM provider contract depend on it) |
| **OpenAPI/Swagger** (SmallRye OpenAPI 4.x) | Diff `/q/openapi` against the baseline; open Swagger UI; check the file-upload fields of the 4 multipart endpoints | Only explainable differences; file pickers render; "Authorize" accepts a Keycloak token |
| **Multipart** — decrypt endpoints and size limits uncovered | `/transit/decrypt/csv`, `/transit/decrypt/pdf`, a large PDF, a CSV with a large `words` array, a missing `file` part | 200 for good input; 400 with the documented message otherwise; no temp-file leak |
| **Configuration** — `application.yml` values come from env vars the unit tests never set | Boot the real jar with production-like env vars; repeat the Phase 0 CORS preflight from the UI origin | No `Unrecognized configuration key` warnings; the preflight returns the same `Access-Control-*` headers as the baseline (this is the check that catches the CORS key removed in 3.28) |
| **Container** | `docker compose up` with the new image | Healthcheck passes; process runs as uid 185; audit file is appended in the existing `logs` volume; startup time and RSS not worse than baseline by a surprising margin |

**Worth making permanent** (not required for the upgrade, but this upgrade is the best moment): a stub-LLM wire-format test (WireMock) and one Vault integration test (Vault Dev Services or Testcontainers). Both would have turned the two largest blind spots above into automatic checks.

## 9. Risk register

| # | Risk | Why it matters here | L | I | Mitigation |
|---|---|---|---|---|---|
| R1 | **Audit trail regression** | Audit is a compliance feature. `DeniedAccessAuditor`/`AuditedRoutes` depend on 2.10 ordering (security rejects before filters; `ResourceInfo` empty) and on internal Quarkus classes. Verified in 3.40.1 sources: classes, signatures, priorities and `@ServerResponseFilter … Throwable` are intact. What is unverified is the **ordering** at runtime. | M | H | `AuditTrailTest` + `AuditLogFileTest` are the gate. The design is defensive (`AuditContext.markRecorded()` guarantees one event per call even if ordering changed). Manual 401/403 checks; update the docs. |
| R2 | **Vault extension 1.x → 4.10.0** | The calls the service makes exist unchanged in 4.10.0 (`encrypt/decrypt` incl. batch with `EncryptionRequest`/`DecryptionRequest`/`ClearData`, `readSecret`). Both engines are now `@ApplicationScoped` classes wrapping reactive engines (so `@InjectMock` still works), but login/renewal/HTTP behaviour changed under the hood and is fully mocked in tests. | M | H | §8.2 Vault check; optional Vault integration test. |
| R3 | **OIDC/Keycloak validation** | 40 releases of OIDC changes; tests never validate a real token. | M | H | §8.2 token matrix on staging. |
| R4 | **Config drift / silent ignore** | Removed keys are ignored with a warning, not an error. **Confirmed in `application.yml`:** `cors: ~: true` (key removed in 3.28 → CORS silently off, UI calls blocked by browsers) and `AUDIT: enable:` (deprecated for removal since 3.26). Everything else in the file carries over (§5.2). | H | M–H | Fix both in commit A; CORS preflight check against the baseline; grep the boot log for `Unrecognized configuration key`. |
| R5 | **JSON-B (Yasson 3) output drift** | Audit JSON lines, API responses and the LLM request are contracts with other systems. | L–M | M | Byte-compare vs baseline. |
| R6 | **LLM REST client migration** | `@RegisterRestClient`/`@RegisterClientHeaders` move to the renamed client stack; zero test coverage. | M | M | Stub-server check; permanent wire-format test. |
| R7 | **Multipart binding / upload limits** | Classic RESTEasy 4 library + annotation removed; decrypt endpoints not covered by tests. | L–M | M | Binding is exercised by `AuditTrailTest` for CSV/PDF encrypt; manual checks for the rest. The 3.38 filename sanitisation does **not** apply: the code binds `java.io.File`, not `FileUpload#fileName()`. |
| R8 | **PDFBox on JDK 21 / UBI 9** | Fonts and AWT availability differ between images. | L | M | Tests run inside the new image during `docker build`; manual PDF round-trip. |
| R9 | **Container / runtime** | UBI 9 base, `curl` for healthcheck, uid and volume permissions. | L | M | §6 checklist; staging first. |
| R10 | **Toolchain** | `quarkus update` on a 2.10 project, Maven 3.9 wrapper, Mockito inline mode, JUnit 6. | L | L | Manual fallback list in §5.2. |

L = likelihood, I = impact (L/M/H).

## 10. Phase 5 — Rollout and rollback

- **Before the first deploy:** record the digest of the image currently in production and tag it (for example `:pre-quarkus3`). [docker-compose.yml](../../docker-compose.yml) uses the mutable `:latest` tag; rollback must go by digest or the explicit tag.
- **Staging first**, with the real Keycloak and Vault, then run the full §8.2 table. The deployment guide ([deployment/README.md](../../deployment/README.md)) describes a staging/production choice.
- **Audit log continuity:** the new image must keep writing to the same `AUDIT_LOG_PATH` in the existing `logs` volume (uid 185 on both bases). The JSON line format must be byte-compatible (§8.2) so downstream consumers need no change.
- **Rollback:** redeploy the previous image digest. There is no database and no data migration; Vault tokens and the audit file are unaffected, so a rollback is clean.

## 11. Out of scope, follow-ups and observations

**Deliberately not part of this upgrade** (each is its own change):
- PDFBox 3.x — a small but real API migration: `PDDocument.load(...)` (3 calls in `PdfService` / `PdfPseudonymizationService`) → `Loader.loadPDF(...)`, and `PDType1Font.HELVETICA` (in `EntityLabelOverlay` and tests) → `new PDType1Font(Standard14Fonts.FontName.HELVETICA)`.
- Java 21 features: virtual threads (`@RunOnVirtualThread`) for the blocking PDF/LLM calls, records for DTOs.
- The optional `quarkus` Maven packaging (3.31+), Quarkus 4.0.
- A real native-image build (see decision 1).

**Observations found while analysing (pre-existing, not caused by the upgrade):**
- `quarkus-smallrye-health` is not a dependency, yet `/q/health` is used by compose, nginx and `healthcheck.sh` (Phase 0 item 5 tells you the current behaviour).
- In the [Dockerfile](../../Dockerfile), `ENV JAVA_OPTS=…` has no effect: the container starts with `CMD java -jar …`, which does not read `JAVA_OPTS` (the UBI `run-java.sh` does). Memory sizing therefore uses plain JVM defaults. Prod already defaults to `quarkus.http.host=0.0.0.0`, so nothing breaks, but the variable is misleading.
- The README refers to `scripts/get-token.sh`, which is not in the repository, and to Dev UI on port 8077.
- **Token audience is not enforced.** The README says tokens must carry `aud: encryption-service` (matching `KEYCLOAK_AUDIENCE`), but nothing sets `quarkus.oidc.token.audience` and the compose file does not pass such a variable. For bearer access tokens Quarkus only checks the audience when that property is set — the same in 2.10 and 3.40.1 (checked in `OidcProvider`), so the upgrade does not change it. See [decision 5](#12-decisions-needed).
- **No timeouts are configured on the LLM REST clients**, so the framework defaults apply: 15 s connect, 30 s read (identical in 2.10 and 3.40.1). A 27B model producing up to 8192 tokens per batch can take longer than 30 s; consider `quarkus.rest-client.llm-primary.read-timeout`.
- **Non-file multipart fields are limited to 2048 bytes** (`quarkus.http.limits.max-form-attribute-size`, default, same in 2.10). `words` and `tokens` of the CSV endpoints are such fields (JSON arrays), so a long list may be rejected independently of the 100M `max-body-size`. Included in the §8.2 multipart check.
- **Compose does not pass the LLM variables.** `docker-compose.yml` forwards the Vault, Keycloak and CORS variables only, so `LLM_MODEL_ENDPOINT`, `LLM_MODEL_ADDRESS` (note the inconsistent suffixes: the primary is `…_ENDPOINT`, the secondary `…_ADDRESS`) and `CLOUD_LLM_API_KEY` always fall back to the file defaults: a hard-coded private-network IP for the primary and `https://api.openai.com` with an empty key for the secondary.
- **A CSV that is not valid UTF-8 is "encrypted" without any error.** Both CSV endpoints decode the upload leniently (invalid bytes become U+FFFD) and then run `line.replace(word, token)` with the words the caller sent. A file exported in Windows-1250 or Latin-2 (common for Romanian Excel exports) therefore no longer matches any word that has diacritics, and the endpoint still answers `200` with that personal data in clear text. This is how the code reads, and it is the same before and after the upgrade (the container already defaults to UTF-8); the new unit test covers only valid UTF-8. Consider answering `400` for malformed input, and for words that were not found.
- **Insecure defaults:** `VAULT_USER`/`VAULT_PASSWORD` default to dev credentials and `CORS_ORIGINS` defaults to `*`. A deployment that forgets the variable silently runs with them. Consider removing the defaults so startup fails instead.

## 12. Decisions needed

1. **Native profile and Docker templates.** The `native` profile and `src/main/docker/Dockerfile.{jvm,legacy-jar,native,native-micro}` are unmaintained generator output (UBI 8, Java 11) and the real image is the root `Dockerfile`. *Recommendation:* delete them. Keep them only if someone actually builds native images — then budget a GraalVM/Mandrel test cycle.
2. **Platform pin.** `3.40.1.2` (recommended; latest in the stream) vs `3.40.1`.
3. **PDFBox.** Patch bump to `2.0.37` now, 3.x later (recommended).
4. **`quarkus update` + hand review of the diff** as the working method (recommended), versus doing everything by hand.
5. **Token audience.** Enforce it (set `quarkus.oidc.token.audience`, add the case to the R3 token matrix) or correct the README that says it is enforced? *Recommendation:* decide separately from the upgrade, so a rejected-token surge cannot be confused with an upgrade regression.
6. **Staging.** Is there an environment with a real Keycloak and Vault to run §8.2? Without it, the two highest-impact risks (R2, R3) cannot be closed before production.

## 13. Definition of done

- [ ] `./mvnw clean verify` green on JDK 21; 9 test classes / 35 tests (plus any added).
- [ ] No `javax.` left in `src`; no `resteasy-multipart-provider`; no `*-reactive-*` artifacts; no `@MultipartForm`.
- [ ] Boot log free of `Unrecognized configuration key`.
- [ ] §8.2 table fully passed on staging; diffs against the Phase 0 baseline reviewed and explained.
- [ ] Image built on `ubi9/openjdk-21`, healthcheck green, audit file appended in the existing volume.
- [ ] Docs updated (README, `docs/logging-audit.md`, Javadoc that cites Quarkus 2.10).
- [ ] Rollback digest recorded.

---

## Execution log

### Commit A — Quarkus 3.40.1.2 + Jakarta EE 10, still `release=17` (2026-11-21, branch `feature/upgrade-java`)

**Baseline** — clean export of `HEAD`, `docker build --target build` on `ubi8/openjdk-17:1.13` (Quarkus 2.10.0.Final, JDK 17): **35/35 tests pass**.

**Update tool** (`update … -Drewrite=true`; it found 26 recipes for 2.10.0.Final → 3.40.1.2):
- *Did:* platform → `3.40.1.2`; `quarkus-rest*` and `quarkus-junit*` renames; `release` 11 → 17; `<argLine>@{argLine}</argLine>`; native-profile properties; `javax.*` → `jakarta.*` in 25 Java files (including `jakarta.json` in a test); the `@InjectMock` import in the 3 tests; 3 changed lines in `application.yml` (not reviewable by the author of this log, see "Open").
- *Did not:* remove `resteasy-multipart-provider` and the `@MultipartForm` annotations; merge the duplicate compiler block; pick the target plugin versions (it chose compiler `3.12.1`, surefire `3.2.3`); fix the CORS key (Quarkus still logs it as unrecognized); rename the key in the test profile. It also left one stray blank line in `AuditedRoutes`.

**Manual edits applied:** removed `resteasy-multipart-provider` and the commented-out block; one compiler-plugin block with `release=${maven.compiler.release}`; compiler `3.15.0`, surefire `3.5.6`; removed the import and the 4 `@MultipartForm` usages in `TransitController` / `PdfController`; `AUDIT` key → `.enabled` in `AuditLogFileTestProfile`; [Dockerfile](../../Dockerfile) on `ubi9/openjdk-17:1.24` with `-Dquarkus.package.jar.type=fast-jar`; Maven wrapper → 3.9.16 (type `source`).

**Results:**

| Check | Result |
|---|---|
| `./mvnw clean verify` on JDK 21 | **35/35 pass**, same as the baseline |
| Dependency tree | no `resteasy-multipart-provider`, no classic RESTEasy; Jakarta REST `3.1.0`. The only `javax.*` jars are test-scoped transitives of Quarkus' own test bootstrap. |
| Class files | major version 61 (Java 17), as intended for this commit |
| Packaged jar, booted with `quarkus.oidc.tenant-enabled=false` | starts in 0.8 s on Quarkus 3.40.1.2; features: cdi, config-yaml, oidc, rest, rest-client, rest-client-jsonb, rest-jsonb, security, vault, … |
| Unauthenticated `POST /transit/encrypt` | `401` + `X-Request-Id` + one `DENIED` audit line in the audit file → the R1 design (`DeniedAccessAuditor`) works on 3.40 |
| CORS preflight from the UI origin | `200` with **no** `Access-Control-*` headers → confirms required edit 1 (§5.2) |
| `GET /q/health` | `404` (no health extension, as flagged in §11) |
| Startup warnings | exactly one: `Unrecognized configuration key "quarkus.http.cors"` |
| `docker build` of the new [Dockerfile](../../Dockerfile) (`ubi9/openjdk-17:1.24`, wrapper 3.9.16) | **builds; 35/35 tests pass inside the image**. The image runs as uid 185, has `curl` (needed by the compose healthcheck) and the `quarkus-app/quarkus-run.jar`; `/opt/code/logs` exists for the audit volume. |

**Config edits applied and re-verified** — committed as `3129bd4` on `feature/upgrade-java` and pushed. Re-run from that exact tree:

| Check | Result |
|---|---|
| `./mvnw clean verify` on JDK 21 | **35/35 pass**; no `Unrecognized configuration key` and no deprecation warnings in the output |
| Boot (`CORS_ORIGINS=https://ui.example.com`), preflight from that origin | `200` with `access-control-allow-origin`, `-methods`, `-headers`, `-allow-credentials: true`, and `access-control-expose-headers` including `X-Request-Id` and the `X-Total-Tokens` family |
| Preflight from another origin | `403 CORS Rejected - Invalid origin` |
| Boot with `CORS_ORIGINS` unset (the file default `*`), arbitrary origin | `200`, origin echoed, `allow-credentials: false` — same semantics as 2.10 (checked in the 2.10.0.Final and 3.40.1 `CORSFilter` sources), so no CORS behaviour change in either configuration |
| Startup log | only the expected `DENIED` audit line at `WARN`; no config warnings |

**Still open**
- Not yet run against real systems: Vault, Keycloak tokens and the LLM clients (§8.2). Commit A passes everything the unit tests and a local boot can see; the gap-closing checks still apply, ideally on staging with the A image before commit B (Java 21) is added.
- Next in line: commit B (§6) — `release` 17 → 21, Dockerfile on `ubi9/openjdk-21:1.24`, explicit UTF-8 for the CSV reader.

### Commit B — Java 21 (2026-11-21, branch `feature/upgrade-java`, on top of `3129bd4`)

**Changes:** `maven.compiler.release` 17 → 21; [Dockerfile](../../Dockerfile) both stages → `ubi9/openjdk-21:1.24`; `new FileReader(file, StandardCharsets.UTF_8)` in both CSV methods of `TransitEncryptionService` plus a regression test (`csvWithDiacriticsIsReadAsUtf8`); root [README](../../README.md) gets a Toolchain section (JDK 21, `./mvnw`) and two stale lines fixed (Dev UI port, runner file name); `docs/logging-audit.md` and the Javadoc of `DeniedAccessAuditor` / `AuditedRoutes` reworded so they state what was observed on 2.10 and what was re-checked on 3.40 (the `AUDIT` key in the doc's YAML is now `enabled`).

**Results:**

| Check | Result |
|---|---|
| `./mvnw clean verify` on JDK 21 at `release=21` | **36/36 pass** (35 existing + the new test); class files are major version 65; no `Unrecognized configuration key`, no deprecation warnings |
| New CSV test under a forced `-Dfile.encoding=ISO-8859-1` default charset | **fails before the fix** (diacritics no longer match the caller's words), **passes after it**. A `-DargLine=…` does not reach the tests because the Quarkus plugin sets `argLine`, so `JAVA_TOOL_OPTIONS` was used. |
| Packaged jar on JDK 21, booted | starts in 0.8 s on Quarkus 3.40.1.2; OpenAPI `200`; CORS preflight returns `access-control-allow-origin`; unauthenticated call gets `401` + `X-Request-Id`; no config warnings |
| JVM agent warnings on 21 | none (the Quarkus plugin passes `-XX:+EnableDynamicAgentLoading` to the test JVM) |
| `docker build` on `ubi9/openjdk-21:1.24` | **builds; 36/36 tests pass inside the image** (JDK 21, UBI 9). The image reports Java `21.0.13`, runs as uid 185, has `curl` (compose healthcheck), `quarkus-app/quarkus-run.jar` and `/opt/code/logs`. Size 673 MB (the JDK 17 image was 646 MB). |

**Not changed on purpose:** `src/main/docker/*` templates and the `native` profile (decision 1 is still open); the security-vs-filter ordering was not re-examined (documented as such); PDFBox stays on `2.0.29` (commit C).

### Commit C — PDFBox 2.0.37 (2026-11-21, branch `feature/upgrade-java`, on top of `d58946d`)

**Change:** `org.apache.pdfbox:pdfbox` `2.0.29` → `2.0.37` in the pom (nothing else).

**What the release notes of 2.0.30 – 2.0.37 say** (read in full; relevant items only):
- **No CVE-numbered fix in PDFBox itself.** The only CVE entry (PDFBOX-5881) concerns the Lucene libraries of the PDFBox tools, which this service does not use.
- **Parser robustness fixes on paths this service uses with uploaded files:** StackOverflow in `PDFStreamParser` (PDFBOX-6038, used by `PdfContentReplacer`) and in `BaseParser` (6041); `ClassCastException` on a broken `PDEmbeddedFilesNameTreeNode` (6025, used by `PdfMappingStore` on the decrypt path); OutOfMemory when extracting text (6146); OutOfMemory in `Type1Lexer` (6043) and in font scanning (5781); a circular-outline fix that PDFBox itself calls a vulnerability (6153; outlines are not traversed here).
- **Text-extraction behaviour changes** that can alter what `PDFTextStripper` (and `EntityLabelOverlay`, which extends it) returns: combining diacritics on surrogate pairs (5747), rotated text across several content streams (5841, then regression-fixed in 5879), CJK shared glyphs (6210). Relevant because of Romanian diacritics.

**Results:**

| Check | Result |
|---|---|
| `./mvnw clean verify` (JDK 21) | **36/36 pass**; no config or deprecation warnings |
| PDF tests, cold run | `PdfContentReplacerTest` 4.3 s (was about 0.2 s). Cause: PDFBox rebuilt its system-font cache `~/.pdfbox.cache` once after the version change. |
| PDF tests, two warm re-runs | 0.2 s again; cache file unchanged — not a regression |
| Dependency tree | `pdfbox:2.0.37`; the `commons-logging` → jboss-logging bridge from Quarkus is unchanged |
| `docker build` (UBI 9 / JDK 21) | **builds; 36/36 pass inside the image**; `PdfContentReplacerTest` 0.19 s in a fresh container, so the font-cache rebuild costs nothing noticeable there |

**Coverage caveat — this bump has a thinner safety net than the others.** The PDF tests use ASCII text in Helvetica only and do not exercise `EntityLabelOverlay` or the full `PdfPseudonymizationService` path. Because 2.0.3x touched text extraction, **run at least one real PDF with Romanian diacritics through `/transit/encrypt/pdf` and `/transit/decrypt/pdf` and compare the result with the same file on the previous build** (§8.2, PDF row). Keep this commit separate so it can be reverted on its own.

**Operational note:** PDFBox keeps a system-font cache in `~/.pdfbox.cache`. After this version change a developer machine rebuilds it once (about 4 s here, then back to normal). In the image the container user (uid 185) has a writable home (`/home/default`), so the cache is written on the first PDF operation of each new container; it is not persisted across container re-creation (no volume covers the home directory), which is cheap because the image has few fonts (about 0.2 s in the container test run).

## Appendix A — `javax` → `jakarta` mapping

| From | To | Occurrences in this repo |
|---|---|---|
| `jakarta.ws.rs.*` | `jakarta.ws.rs.*` | 42 imports |
| `jakarta.inject.*` | `jakarta.inject.*` | 12 |
| `jakarta.json.bind.*` | `jakarta.json.bind.*` | 12 |
| `jakarta.enterprise.context.*` / `.inject.*` | `jakarta.enterprise.context.*` / `.inject.*` | 10 / 3 |
| `jakarta.json.*` (tests only) | `jakarta.json.*` | 3 |
| `jakarta.annotation.PostConstruct`, `jakarta.annotation.security.RolesAllowed` | `jakarta.annotation.…` | 2 |

Files containing `javax.` in `src/main`: `AuditContext`, `AuditEvent`, `AuditFilter`, `AuditLogger`, `AuditRecorder`, `AuditedRoutes`, `DeniedAccessAuditor`, `PrimaryLlmClient`, `SecondaryLlmClient`, `KeyController`, `PdfController`, `TransitController`, `ChatCompletionRequestDto`, `UsageDto`, `GlobalExceptionMapper`, `LlmAuthHeaderFactory`, `TransitEncryptionService`, `StructuredPiiDetectorService`, `EntityExtractionService`, `PdfMappingStore`, `PdfPseudonymizationService`, `PdfService`. In `src/test`: `AuditTrailTest`, `AuditLogFileTest`.

## Appendix B — How this plan was prepared, and what is *not* verified

**Read:** [pom.xml](../../pom.xml), [Dockerfile](../../Dockerfile), `src/main/docker/*`, [docker-compose.yml](../../docker-compose.yml), the deployment files, the README/docs, all imports of the 61 Java files, and in full the audit, controller, DTO/form, REST-client, config-mapping, Vault-service and exception-mapper classes plus the Quarkus-specific tests.

**Checked against upstream (not from memory):**
- Quarkus wiki migration guides 3.0 – 3.41 (all read for relevance; the cited ones are listed below).
- Quarkus **3.40.1 sources:** the two security exception mappers, `@MultipartForm`/`@RestForm`/`ResteasyReactiveClientProblem`, `@ServerRequestFilter`/`@ServerResponseFilter`/`@ServerExceptionMapper` semantics, `CurrentVertxRequest`, `io.quarkus.test.InjectMock`, Maven/JDK requirements.
- Platform BOM `io.quarkus.platform:quarkus-bom:3.40.1.2` (which artifacts are managed — e.g. `quarkus-resteasy-reactive` is **not**; Vault `4.10.0`; REST Assured `6.0.1`) and the 3.40.1 application BOM (Mockito `5.21.0`, JUnit `6.1.3`, Yasson `3.0.5`).
- Quarkiverse Vault `4.10.0` sources (method signatures, `@ApplicationScoped`, config keys).
- **Every key of `application.yml`** against the 3.40.1 config classes (`CORSConfig`, `ServerLimitsConfig`, `BodyConfig`, `VertxHttpConfig`, `AccessLogConfig`, `LogRuntimeConfig`, the OpenAPI document config, `RestClientsConfig`) and, where a default could have changed, against 2.10.0.Final; OIDC audience handling in `OidcProvider` / `OidcIdentityProvider` for both versions.
- Maven Central metadata (versions of Quarkus, PDFBox, Maven) and the Red Hat registry (UBI 9 OpenJDK 21 tags).

**Not done / not verified:**
- **Nothing was compiled, built or run.** All statements about runtime behaviour are derived from sources and guides.
- `application.yml` was supplied as pasted text (reading it from disk was blocked in the session). It was checked key by key, but the **environment variables of the deployed service were not seen**, so the effective values (for example `CORS_ORIGINS`, the LLM endpoints) are unknown.
- The runtime **ordering** of security checks vs JAX-RS filters in 3.40 ([R1](#9-risk-register)) is unverified; the tests are the arbiter.
- `quarkus update` has not been tried on this project; the manual list in §5.2 is the fallback.
- Quarkus 4.0 was not evaluated.

**Sources:** [Quarkus update guide](https://quarkus.io/guides/update-quarkus) · migration guides [3.0](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.0), [3.7](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.7), [3.9](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.9), [3.10](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.10), [3.13](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.13), [3.16](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.16), [3.19](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.19), [3.23](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.23), [3.26](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.26), [3.28](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.28), [3.31](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.31), [3.35](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.35), [3.38](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.38), [3.40](https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.40).
