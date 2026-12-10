# Alligator 2nd Year Technical Release

### Alligator 1.0.0 - Semantic Table Interpretation with Enhanced Entity Linking

- **Release date**: 2026-12-09
- **Repository**: [github.com/unimib-datAI/alligator-emd](https://github.com/unimib-datAI/alligator-emd)
- **Release/tag**: [1.0.0 Release](https://github.com/unimib-datAI/alligator-emd/releases/tag/1.0.0)
- **Release owner/contact**: University of Milan-Bicocca, [alligator@unimib.it](mailto:alligator@unimib.it)
- **Previous version**: 0.9.0 (beta)
- **Status**: Stable

### Summary

Alligator is a production-ready Python library and REST API for semantic table interpretation and entity linking. This release provides stable functionality for linking entity mentions in tabular data to knowledge graph entities, with automatic column classification, type detection, and scalable processing capabilities. The system has been integrated into the SemT-X framework for interactive table enrichment and human-in-the-loop validation.

### Tool Update

#### Core Capabilities

**Entity Linking System**
- Cell-level entity linking using candidate retrieval from knowledge graphs (LamAPI)
- Two-stage ML ranking: primary rank + confidence-based reranking
- Context-aware disambiguation using row-level information
- Confidence scoring for candidate matches

**Column Classification & Typing**
- Automatic Named Entity (NE) vs Literal (LIT) detection using spaCy NER
- Column-level type inference from entity mentions
- Property detection and linking to knowledge graph concepts
- Support for custom type specifications

**Retrieval Heuristics**
- Entity retrieval with fuzzy retry: re-queries with fuzzy matching when exact lookups lack name matches (edit distance threshold: 0.9)
- Reciprocal rank fusion (RRF) for merging exact and fuzzy results with score combination
- Column type inference: identifies dominant types from initial lookups and re-queries to surface same-name entities of the correct type ranked lower
- Improved entity candidate ranking and filtering

**Performance & Scalability**
- Batch processing for handling large volumes of tabular data
- MongoDB caching for improved performance on repeated operations
- Multiprocessing and async operations support
- Efficient in-memory processing with numpy arrays

**Logging & Transparency**
- Structured logging with debug-level result inspection
- Clear information logging for high-level operations
- Removal of debug print statements for production cleanliness

#### Integration Features

- REST API endpoint for programmatic access
- Python CLI for command-line usage
- Docker Compose deployment with MongoDB backend
- Configuration via environment variables and Python parameters

### Requirements and Compatibility

**Supported Platforms/Runtimes**
- Python >= 3.10
- Linux, macOS, Windows (via WSL or Docker)
- MongoDB >= 7.0 (for caching)
- CUDA 12.x support (optional, for GPU acceleration)

**Dependencies/Integrations**
- pandas >= 2.0
- numpy < 2.0
- TensorFlow >= 2.21.0 (ML ranking models)
- spaCy with en_core_web_sm model (NER)
- aiohttp and FastAPI (async processing and REST API)
- LamAPI (entity and literal retrieval endpoints)
- MongoDB (caching and result storage)

**Supported Versions**
- LamAPI: tested with current production version
- Wikidata/DBpedia: via LamAPI integration
- MongoDB: 7.0+
- TensorFlow: 2.21.0 (with CUDA 12.9+ for Blackwell GPUs)

**Compatibility with Previous Versions**
- Configuration format is compatible with v0.9
- API signatures remain stable
- Database format changes are handled transparently
- Minor breaking changes in internal APIs (documented in changelog)

**Known Limitations**
- Requires knowledge graph access via LamAPI endpoint
- Performance depends on knowledge graph response times
- Large tables (>10K rows) may require significant memory
- NER quality depends on spaCy model accuracy
- Fuzzy matching may introduce false positives in ambiguous cases

### Installation and Deployment

#### Local Installation

1. Clone the repository:
```bash
git clone https://github.com/unimib-datAI/alligator-emd.git
cd alligator-emd
```

2. Install dependencies:
```bash
pip install -e .
python -m spacy download en_core_web_sm
```

3. Configure environment (`.env`):
```env
ENTITY_RETRIEVAL_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
ENTITY_RETRIEVAL_TOKEN=your_token_here
MONGO_URI=mongodb://localhost:27017
```

#### Docker Deployment

```bash
docker compose up -d
```

Starts:
- MongoDB (port 27017)
- FastAPI backend (port 8000)
- Optional: PostgreSQL, Jupyter notebook server

#### REST API Usage

```bash
curl -X POST http://localhost:8000/api/tables \
  -H "Content-Type: application/json" \
  -d '{
    "dataset_name": "example",
    "table_name": "data",
    "data": [...],
    "classified_columns": {"NE": {"0": "PERSON"}}
  }'
```

For complete API documentation, see the main repository.

### Security, Privacy, and Data Handling

**Data Processing**
- Tables are processed in-memory during annotation
- Results are stored in MongoDB with configurable retention
- No data is transmitted outside your environment (except to LamAPI as configured)

**Access Control**
- LamAPI access via authentication token (configure in environment)
- MongoDB should be deployed with proper authentication

**Logging & Monitoring**
- Structured logging of processing steps (configurable level)
- Sensitive information is excluded from logs
- Debug logs contain full results (use only in development)

**Operator Responsibilities**
- Secure storage of LamAPI tokens in `.env` files
- MongoDB authentication and network security configuration
- Regular backups of cached results in MongoDB
- Monitoring of processing performance for large batches

### Documentation

- **Tool description**: [docs/README.md](./README.md)
- **User guide**: [docs/User_documentation.md](./User_documentation.md)
- **Full documentation & examples**: [Main Repository](https://github.com/unimib-datAI/alligator-emd)
- **API/technical reference**: [github.com/unimib-datAI/alligator-emd - API Docs](https://github.com/unimib-datAI/alligator-emd)

### Demo and Media

- **Demo video**: N/A
- **Example notebooks**: Available in [main repository examples/](https://github.com/unimib-datAI/alligator-emd/tree/main/examples)
- **Sample datasets**: Available in [main repository tables/](https://github.com/unimib-datAI/alligator-emd/tree/main/tables)

### Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 ([https://cordis.europa.eu/project/id/101189771](https://cordis.europa.eu/project/id/101189771))
