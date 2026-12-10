# DAVE — User documentation

## Documents

| Document | For | Link |
|---|---|---|
| User guide (PDF, 11 pages) | End users: search, document view, annotations, chat | [user_guide.pdf](./user_guide.pdf) |
| Tool description and installation | Operators | [README.md](./README.md) |
| Quick start checklist | Operators | [docs/QUICK_START_CHECKLIST.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/QUICK_START_CHECKLIST.md) |
| Keycloak setup | Operators | [docs/KEYCLOAK_SETUP.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/KEYCLOAK_SETUP.md) |
| Environment variables | Operators | [docs/ENVIRONMENT_VARIABLES.md](https://github.com/unimib-datAI/DAVE/blob/development/docs/ENVIRONMENT_VARIABLES.md) |
| Release notes, year 2 | Everyone | [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md) |

The section below covers the features added in this release.

## What's new in DAVE 2.0 (for users)

### Collections
Documents are organised in **collections**, for example one per case or project. Pick the active collection from the collection selector: search, entity browsing and chat all work on that collection only. Create a collection from the collections page, then upload documents into it.

### Asking questions: answer modes
Open the chat panel and pick the **Answer mode** next to the input:

- **Standard RAG** — one retrieval step, then the answer. Fastest.
- **Agent mode** (default) — several AI agents rewrite the question, retrieve from the documents, check the context and verify the citations. Slower but more thorough; the steps are shown while it works.
- **Deep research** — splits the question into sub-questions, searches the documents over several rounds and writes a long, cited report. Takes minutes.

Each sentence of an answer carries citations: hover or click them to see the passages, and open the document at the cited text. Use **Show full prompt** on a message to see exactly what was sent to the model.

### Real names and anonymized names
If the documents were pseudonymized at upload, the **global toggle** in the header switches between anonymized names and real names (*Show real names* / *Hide real names*). The toggle is only available if your role has the *De-anonymize* permission. Search works on the version you are viewing.

### Uploading documents
In a collection, click **Upload documents**, then choose the **JSON** (GateNLP) or **TXT** tab. Tick *Anonymize documents* to pseudonymize them; optionally list the entity types to anonymize (comma-separated; empty means all). The upload runs in the background: you can close the dialog and follow progress in the notification center.

### Exploring and fixing entities
- The **Entities clusters** page of a collection lists every entity found in the collection (or in one document), grouped by type. Click a mention to open the document at that point.
- **Merge clusters** when the same entity was split into several clusters: pick the source and destination cluster (or accept a suggestion), check them, and confirm. You can swap source and destination before confirming.
- In the document view, entity types appear exactly as named in the annotations, each with its own color.

### Faceted search
The search page combines a free-text search bar with **facets**: filters built from the entities found in the documents of the active collection.

- **One facet per entity type.** Each facet (for example *persona*, *luogo*, *organizzazione*, or *PERSON*, *ORG*, depending on the annotations) lists the entities of that type, with the number of distinct entities in brackets. Entities that refer to the same real-world thing are grouped into one entry, and entities linked to a knowledge base are marked with a link icon.
- **Find inside a facet.** Each facet has its own search box (*Find …*) to look up an entity by name, even among those not shown yet. The first 20 entities are listed; use *Show more* / *Show less* to page through the rest.
- **Selecting filters.** Tick one or more entities to filter. The documents that mention a selected entity are moved to the top of the results and show which filters they match. The active filters appear as chips above the results: remove one by clicking it, or use *Clear all filters*.
- **Asking the chat about the filtered documents.** When filters are applied, the chat can restrict its answers to the documents that match them, so you can, for example, select a person and ask questions only about the documents that mention them.
- **Anonymized names.** Facet entries follow the global anonymization toggle: they show pseudonyms or real names like the rest of the interface.
- **Per-collection configuration.** In the collection settings (*Edit collection config*), you can choose the **order of the facets** (*Facet filters order*), hide entity types that are not useful from the facets (*Types to hide*) and change the color of each entity type.
- **Fast on large collections.** Facets are pre-computed and cached for each collection, so they load quickly and are searched on the server instead of in the browser.

### Settings
- **Settings → LLM**: use your own OpenAI-compatible endpoint (URL, API key, model), adjust temperature, maximum length, thinking level and system prompt. Use *Test connection* before saving; *Clear* returns to the server default.
- **Settings → Annotation configuration**: create, save and set as active the annotation configurations of your collections.
- **Admin** (admin role only): **Permissions** sets which roles may upload, edit, de-anonymize, chat or use developer mode; **Users** creates accounts and assigns roles.

### Language
The interface is available in English and Italian.

## Getting help
Open an issue at https://github.com/unimib-datAI/DAVE/issues.
