# Alligator User Documentation

> For the complete and up-to-date user guide, see the [main repository documentation](https://github.com/unimib-datAI/alligator-emd).

## Quick Start

### Installation

1. Clone the main repository:
```bash
git clone https://github.com/unimib-datAI/alligator-emd.git
cd alligator-emd
pip install -e .
```

2. Download SpaCy model for Named Entity Recognition:
```bash
python -m spacy download en_core_web_sm
```

3. Set up environment variables in `.env`:
```env
ENTITY_RETRIEVAL_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
ENTITY_RETRIEVAL_TOKEN=your_token_here
MONGO_URI=mongodb://localhost:27017
```

### Basic Usage

#### Using the Python API

```python
from alligator import Alligator
import os
from dotenv import load_dotenv

load_dotenv()

gator = Alligator(
    input_csv="./tables/example.csv",
    dataset_name="example_dataset",
    table_name="example_table",
    entity_retrieval_endpoint=os.environ["ENTITY_RETRIEVAL_ENDPOINT"],
    entity_retrieval_token=os.environ["ENTITY_RETRIEVAL_TOKEN"],
    mongo_uri="mongodb://localhost:27017",
)

gator.run()
```

#### Using the CLI

```bash
python3 -m alligator.cli \
  --gator.input_csv tables/example.csv \
  --gator.entity_retrieval_endpoint "https://lamapi.hel.sintef.cloud/lookup/entity-retrieval" \
  --gator.entity_retrieval_token "your_token_here" \
  --gator.mongo_uri "mongodb://localhost:27017"
```

## Key Features

### 1. Automatic Column Classification

Alligator automatically detects whether each column contains:
- **Named Entities (NE)**: Person names, organizations, locations, etc.
- **Literals (LIT)**: Numbers, strings, dates, and other non-entity values

### 2. Entity Linking

For Named Entity columns:
- Retrieves candidate entities from a knowledge graph
- Ranks candidates using ML models
- Considers row context for disambiguation
- Assigns confidence scores

### 3. Column Type Detection

Alligator infers column types from the entities found:
- Automatically groups entities by type
- Links columns to knowledge graph concepts
- Supports custom type specifications

### 4. Flexible Configuration

Control processing with parameters:
- `max_candidates`: Number of candidates to retrieve per mention
- `candidate_retrieval_limit`: Maximum candidates from knowledge graph
- `max_candidates_in_result`: Final candidates to output per cell
- `fuzzy_retry`: Re-query with fuzzy matching when exact lookup has no name match
- `column_type_retrieval`: Infer column types and re-query to improve results

## Processing Pipeline

1. **Input**: CSV table with structured data
2. **Column Classification**: NE vs LIT detection
3. **Named Entity Recognition**: Identify mentions in NE columns
4. **Candidate Retrieval**: Query knowledge graph (LamAPI)
5. **Entity Disambiguation**: ML-based ranking and scoring
6. **Type Inference**: Column-level type detection
7. **Output**: JSON annotations with linked entities and types

## Output Format

Alligator produces JSON output with:
- Cell-level entity links with confidence scores
- Column-level type annotations
- Metadata about the annotation process

## Deployment

### Using Docker

A Docker Compose setup is available in the main repository for easy deployment with:
- MongoDB for caching
- FastAPI backend for REST API access
- PostgreSQL support

Refer to the main repository for full deployment instructions.

## Support & Documentation

For more detailed information, troubleshooting, and advanced usage:
- **Main Repository**: https://github.com/unimib-datAI/alligator-emd
- **Issue Tracker**: https://github.com/unimib-datAI/alligator-emd/issues
- **Contributing Guide**: https://github.com/unimib-datAI/alligator-emd/blob/main/CONTRIBUTING.md

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 ([https://cordis.europa.eu/project/id/101189771](https://cordis.europa.eu/project/id/101189771))
