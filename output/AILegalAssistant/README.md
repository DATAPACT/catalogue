# AI LEGAL ASSISTANT

Powered by

<!--<p align="left">
  <a href="https://www.ijs.si/"><img src="https://www.ijs.si/ijsw/Rubrike?action=AttachFile&do=get&target=000-modra.jpg" alt="Jožef Stefan Institute (JSI) logo" width="220"></a>
</p>-->

<img src="./images/jsi-logo.png" width="200" alt="JSI Logo" />

## **General Description**

AI Legal Assistant tool is a Retrieval-Augmented Generation assistant for compliance. This codebase implements a RAG assistant focused on EU AI-related regulations. It segments the laws, builds embeddings, retrieves relevant articles, and generates answers while displaying both sources and the LLM response. Answers come from an LLM after the retrieved articles are re-ranked.

## **Commercial Information**

| Organisation (s)             | License Nature           | License |
| ---------------------------- | ------------------------ | ------- |
| Jožef Stefan Institute (JSI) | Open Source (permissive) | MIT     |

(Repo is MIT-licensed.) 

## **Top Features**

* Covers four cornerstone EU regulations: **AI Act**, **Data Act**, **Data Governance Act**, **GDPR**. 
* Retrieval with **LanceDB** + **SQLite** metadata separation for efficient search & rich display. 
* **Re-ranking** using `BAAI/bge-reranker-base` for higher precision answers. 
* **Two app modes**: public (simple) and testing (configurable model, tokens, temperature, embedding/re-ranker). 
* **Transparency UX**: shows query, retrieved articles, constructed prompt, and model response.
* The public app has example queries and can keep the API key for the session.
* The testing app lets the user to set the number of responses, the number of articles, the similarity threshold and the prompt template, besides the model, tokens, temperature and embedding/re-ranker models.

## **Architecture**

**High-level flow**

1. **Ingestion & Parsing** → Scrape official regulation sites, store per-regulation JSON, split into overlapping passages with metadata (regulation, chapter, article, passage no.). 
2. **Embeddings & Storage** → Create passage embeddings, normalize, store metadata in SQLite and vectors in LanceDB. 
3. **Retrieval** → Vector similarity search in LanceDB, then re-rank pairs [query, passage] with `BAAI/bge-small-en-v1.5`; merge passages back to full articles. The search takes 30 candidates, keeps those with cosine similarity of at least 0.3, re-ranks them with bge-reranker-base and returns up to 7 articles.
4. **Application Layer** → FastAPI/Uvicorn web app (public & testing variants) constructs a prompt with retrieved context and calls OpenAI (default gpt-4.1-mini); UI shows user query, retrieved articles, prompt, and LLM answer. 

## **Component Definition**

* `data/*` — per-regulation folders with scrapers and JSON outputs (e.g., `parsing_ai_act.py`, `ai_act.json`). 
* `embed_store_data.py` — merges JSONs, computes embeddings (BAAI/bge-small-en), writes SQLite metadata and LanceDB vectors. 
* `retrieving_articles.py` — candidate retrieval via cosine similarity + re-ranking with `all-MiniLM-L6-v2`. 
* `app_public.py` / `app_testing.py` — FastAPI apps (default parameters vs. configurable testing). 
* `Dockerfile`, `package_requirements.txt`, `lancedb_files/*`, `data/*/*.db` — API helpers, containerization, dependencies, vector/SQL stores.
* `api_script.py`- example client for the /query endpoint
* `run_app.bat` - launcher

## **Screenshots**

<img src="./images/legal.png" width="1200" alt="AI Legal Assistant" />


## **Expected KPIs**

| What (Types)            | How (Process)                                                                       | Values                                                                                                                                                                        |
| ---------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Answer Relevance | Benchmark on compliance questions derived from regulatory documents | Recall@10> 0.85 |

## **How To Install**

| Project Links                                                                                    |
| ------------------------------------------------------------------------------------------------ |
| **Software GitHub Repository** → JSI AI LEGAL ASSISTANT [lrei/legal-AI](https://github.com/lrei/legal-AI) |

### Requirements

* **Python** 3.10+
* **OpenAI API key** (required to generate model responses)
* (Optional) **Docker** Desktop for containerized run 

### Software

* Clone: `git clone https://github.com/lrei/legal-AI`.
* Install deps: `pip install -r package_requirements.txt`

### Summary of installation steps

* **Preferred**: create venv → install requirements → run batch or start Uvicorn.
* **Docker**: build image → run container → open `http://localhost:8001`. 

### Detailed steps

**Option A — Local (venv)**
  
```bash
cd legal-AI
# Name the virtual environment myenv
python -m venv .venv
# Activate (Windows): .venv\Scripts\activate
# Activate (Unix): source .venv/bin/activate
pip install -r package_requirements.txt
# Public app
cd app-public
python app_public.py
# then open http://localhost:8001
```

(As in repo, you can also use the provided `run_app.bat` after pointing it to your absolute path.) 

**Option B — Docker**

```bash
cd legal-AI
docker build --no-cache -t legal-ai-app .
docker run -d -p 8001:8001 --name legal-ai-container legal-ai-app
# then open http://localhost:8001
```

## **How To Use**

1. Open the UI at `http://localhost:8001/`.
2. Enter your legal query and your **OpenAI API key**.
3. Submit to see the **retrieved legal articles**, the **constructed prompt**, and the **LLM response**.
4. List all the settings in the testing app.
5. For programmatic use, edit the parameters in api_script.py and run python api_script.py while an app is running.

## **Other Information**

* Academic context & citation:

  * Makovec, Rei, Novalija — *Preparing AI for Compliance: Initial Steps of a Framework for Teaching LLMs to Reason About Compliance*, RuleML/DeRiVE 2024 (CEUR-WS Vol-3816). ([GitHub][1])

## **OpenAPI Specification**

n/a

## **Additional Links**

* Paper (CEUR-WS): “Preparing AI for Compliance…” (open access). ([GitHub][1])

---

[1]: https://github.com/lrei/legal-AI "GitHub - lrei/legal-AI: Legal LLM assistant for EU Artificial Intelligence laws"
