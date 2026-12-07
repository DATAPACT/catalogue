<div class="tool-header">
  <h1 style="margin:0 0 12px 0;">Crocodile</h1>
  <a href="https://www.sintef.no/">
    <img src="./images/sintef_logo.svg" alt="SINTEF logo" width="220">
  </a>
</div>

## **General Description**
Crocodile is a Python library that performs entity linking over tabular data to support dataset enrichment and annotation. It connects cell values to canonical entities or knowledge base entries, helping improve data quality and enabling downstream analytics on enriched datasets.

## **Related Compliance aspects**
- Data/AI pipeline step implementation for data enrichment

## **Main Goal/Functionalities**
- Entity linking on tabular data
- Automated dataset enrichment and annotation
- Improve annotation quality for downstream use

## **Architecture**
The picture below shows the component in the DATAPACT architecture.
![Crocodile_Architecture](./images/crocodile_architecture.svg)

## **Component Definition**
Crocodile links entity mentions in tabular fields to canonical entities or knowledge bases, enriching datasets with standardized identifiers and metadata. This supports evaluation workflows and improves annotation consistency and quality across representative data samples.

## **Screenshots**
n/a

## **Commercial Information**

| Organisation (s) | License Nature | License |
|------------------|----------------|---------|
| SINTEF | Open Source | Apache-2.0 |

## **Expected KPIs**

| What (types) | How (Process) | Values |
|--------------|----------------|--------|
| **Entity Linking Accuracy (Benchmark Evaluation)** | Evaluate Precision@1 on the published benchmark datasets (Movies, Companies, Spend Network) available on Zenodo (https://zenodo.org/records/17160156). | Precision@1 ≥ 0.98 on Movies, ≥ 0.98 on Companies, and ≥ 0.56 on Spend Network (SN). |
| **Performance – Processing Throughput** | Benchmark Crocodile under documented reference infrastructure. Measure total wall-clock time for fixed-size input. | Process ≥ 100 rows within ≤ 60 seconds (end-to-end, including retrieval and ranking) |
| **Caching Mechanism & Performance Impact** | Evaluate system behaviour with caching enabled versus disabled on identical benchmark datasets. Measure cache hit ratio and total runtime difference. | Caching mechanism implemented and documented. Cache hit statistics exposed and positive runtime reduction observed when cache is enabled |

## **Related Project Links**
| Project Links |
| ------------- |	
| Software GitHub Repository --> Crocodile software <https://github.com/enRichMyData/crocodile> |

## **How To Install**
Crocodile is a Python library (Python 3.9 or newer). It needs a MongoDB instance and an entity retrieval service compatible with LamAPI.

### Detailed steps

1. Install the package from PyPI:
   ```bash
   pip install crocodile-linker==0.1.1
   # optional FastAPI app dependencies
   pip install 'crocodile-linker[app]==0.1.1'
   ```
   Or install the same version from source:
   ```bash
   git clone https://github.com/enRichMyData/crocodile.git
   cd crocodile
   git checkout v0.1.1
   pip install -e .
   ```
2. Download the spaCy model:
   ```bash
   python -m spacy download en_core_web_sm
   ```
3. Start MongoDB, for example `docker run -d -p 27017:27017 mongo`, or use the `docker-compose.yml` of the upstream repository.
4. Create a `.env` file with the entity retrieval service:
   ```ini
   ENTITY_RETRIEVAL_ENDPOINT=https://lamapi.hel.sintef.cloud/lookup/entity-retrieval
   ENTITY_RETRIEVAL_TOKEN=<your token>
   ```

## **How To Use**

From the command line:

```bash
python3 -m crocodile.cli \
  --croco.input_csv tables/imdb_top_1000.csv \
  --croco.entity_retrieval_endpoint "$ENTITY_RETRIEVAL_ENDPOINT" \
  --croco.entity_retrieval_token "$ENTITY_RETRIEVAL_TOKEN" \
  --croco.mongo_uri "localhost:27017"
```

From Python:

```python
import os
import pandas as pd
from crocodile import Crocodile

df = pd.read_csv("./tables/imdb_top_1000.csv")
croco = Crocodile(
    input_csv=df,
    dataset_name="cinema",
    table_name="imdb",
    entity_retrieval_endpoint=os.environ["ENTITY_RETRIEVAL_ENDPOINT"],
    entity_retrieval_token=os.environ["ENTITY_RETRIEVAL_TOKEN"],
    return_dataframe=True,
)
result_df = croco.run()
```

Column types (named entity, literal, ignored) and the other options are described in the [upstream README](https://github.com/enRichMyData/crocodile#usage).

## **Other Information**

Version in DataPACT: 0.1.1 ([release](https://github.com/enRichMyData/crocodile/releases/tag/v0.1.1), PyPI [`crocodile-linker` 0.1.1](https://pypi.org/project/crocodile-linker/0.1.1/)). Contact: Roberto Avogadro, SINTEF. Crocodile has not been developed further in DataPACT; see the [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md).

## **OpenAPI Specification**

n/a

## **Additional Links**

- [User documentation](./User%20documentation.md)
- [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md)
- [2nd Year Release Summary](./2nd%20Year%20Release%20Summary.md)
