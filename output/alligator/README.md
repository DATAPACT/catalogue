# Alligator

<img src="./images/UNIMIB-logo.png" alt="UniMiB Logo" width="100"/>

**Alligator** is a tool for semantic table interpretation and entity linking over tabular data.

## About This Repository

This is a documentation repository for **Alligator**. The main development happens at:  
👉 **[Main Repository: github.com/unimib-datAI/alligator-emd](https://github.com/unimib-datAI/alligator-emd)**

For installation, usage, contributing, and technical details, please refer to the main repository.

## Overview

Alligator provides efficient and scalable entity linking capabilities for tabular data, designed to:

- Link entity mentions in table cells to knowledge graph entities (e.g., Wikidata, DBpedia)
- Classify columns as Named Entity (NE) or Literal (LIT) content
- Detect and link column types and properties at the schema level
- Rank candidate entities using ML-based two-stage ranking
- Support batch processing with MongoDB caching for improved performance

## Main Functionalities

### Entity Linking
Seamlessly link entities within tabular data using advanced ML models and knowledge graph lookups. The system performs:
- Candidate entity retrieval from knowledge graphs
- Cell-level entity disambiguation using context from table rows
- Confidence scoring for ranking candidate matches

### Column Classification & Typing
Automatically detect and classify column content:
- Named Entity (NE) vs. Literal (LIT) detection
- Column type inference from entity mentions
- Column property detection

### Scalable Processing
- Multiprocessing and async operations for large datasets
- Built-in MongoDB caching for repeated operations
- Batch processing optimization
- Support for tables with thousands of rows

### ML-based Ranking
Two-stage ML ranking approach:
1. **Rank**: Primary candidate scoring
2. **Rerank**: Refinement using context and confidence estimation

## Documentation

For detailed information, see the main repository:
- [Installation Guide](https://github.com/unimib-datAI/alligator-emd)
- [User Guide](https://github.com/unimib-datAI/alligator-emd)
- [API Documentation](https://github.com/unimib-datAI/alligator-emd)
- [Examples](https://github.com/unimib-datAI/alligator-emd/tree/main/examples)

## Related Project Links

| Organization | License | Repository |
|---|---|---|
| University of Milan-Bicocca | Apache 2.0 | [github.com/unimib-datAI/alligator-emd](https://github.com/unimib-datAI/alligator-emd) |

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 ([https://cordis.europa.eu/project/id/101189771](https://cordis.europa.eu/project/id/101189771))
