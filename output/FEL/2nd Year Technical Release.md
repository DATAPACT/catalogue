### FEL (Fairness Encoding in Logic Tensor Networks) v2.0.0

- Release date: 2026-12-04
- Repository: [https://github.com/unimib-datAI/FEL](https://github.com/unimib-datAI/FEL) (code); [https://github.com/DATAPACT/FEL](https://github.com/DATAPACT/FEL) (catalogue)
- Release/tag: [v2.0.0](https://github.com/unimib-datAI/FEL/releases/tag/v2.0.0)
- Release owner/contact: datAI Lab, University of Milano-Bicocca, via [GitHub issues](https://github.com/unimib-datAI/FEL/issues)
- Previous version: N/A (no earlier tagged release)
- Status: beta

### Summary

FEL reduces bias in binary classification on tabular data by encoding fairness as logical axioms in Logic Tensor Networks. This release turns the research code into a configurable command-line tool. Data scientists and auditors can train a fairness-aware model on their own dataset, compare it with a baseline, run it on new data and inspect fairness and accuracy metrics.

### Tool update

**New and changed capabilities**

- Separate training and inference scripts (`src/training.py`, `src/inference.py`) that work on custom CSV datasets.
- Model, data and training parameters are set in a YAML file instead of in the code.
- "Positive/negative" labels renamed to "favourable/unfavourable" in the configuration.
- The fairness axiom can be enabled, disabled and weighted from the configuration.
- Inference works on labelled and unlabelled data, and saves predictions to CSV.
- Plots of training metrics, and per-group plots for the test split and for inference.
- Progress bar during training.
- User guide.

### Requirements and compatibility

- Supported platforms/runtimes: Docker. The image is based on `tensorflow/tensorflow:2.11.0-gpu-jupyter`. The documented run command needs an NVIDIA GPU and the NVIDIA Container Toolkit.
- Dependencies/integrations: TensorFlow 2.11, LTN (Logic Tensor Networks), Fairlearn, AIF360 and the other packages in `requirements.txt`.
- Compatibility with previous versions: there is no earlier tagged release. Scripts and configurations based on the earlier experimental code are not compatible.
- Known limitations:
  - Only binary target variables and binary sensitive features are supported. All input values must be numerical, without missing values.
  - The fairness axiom targets statistical (demographic) parity. Equalized Odds metrics are reported but not optimised.
  - The sensitive feature is also an input of the model.
  - Inference scales the features using the dataset passed to it, not the training data. Predictions can therefore change with the batch, and very small batches are not reliable.
  - Versions in `requirements.txt` are not pinned, so later image builds may install different package versions.
  - Training overwrites the fairness settings in `src/KnowledgeBaseAxioms.json`, and outputs in `models/` are replaced at each run.
  - FEL does not guarantee that a model is fair or legally compliant.

### Upgrade and migration

No migration is needed: this is the first tagged release. Users of earlier code should write a YAML configuration (see the Configuration Guide in the [tool description](./README.md)) and use the new scripts.

### Installation and deployment

**1. Prerequisites**

1. Install Git and Docker
2. The documented run command uses an NVIDIA GPU (`--gpus all`), which needs the NVIDIA Container Toolkit
3. Prepare a CSV dataset with a header row and only numerical values
4. Create a YAML config file (example: `config.yaml` in the repository)

**2. Get the code and build the Docker image**

```bash
$ git clone https://github.com/unimib-datAI/FEL.git
$ cd FEL
$ docker build -t my_env .
```

**3. Run the container**

```bash
$ docker run --gpus all -it -v $(pwd):/home/developer/ -w /home/developer my_env bash
```

**4. Inside the container**

**Train a fair model**:

```bash
$ python src/training.py --config ./config.yaml --dataset ./datasets/compas.csv
```

**Run inference on data with ground truth**:

```bash
$ python src/inference.py --config ./config.yaml --dataset ./datasets/compas.csv --model ./models/kb.npz
```

**Run inference on data without ground truth**:

```bash
$ python src/inference.py --config ./config.yaml --dataset ./datasets/compas.csv --model ./models/kb.npz --no-gt
```

Run all commands from the root folder of the repository.

Training outputs:

- `models/kb.npz` (trained model)
- `models/test_metrics.png` and `models/test_group_metrics.png`

Inference outputs:

- `models/predictions.csv` (always)
- `models/inference_metrics.png` (only when GT is present)

### Security, privacy, and data handling

- Training and inference run inside the user's own container. Datasets, models and predictions stay in the mounted repository folder.
- Building the image downloads packages and public benchmark datasets (COMPAS, German Credit, Adult) from external sites.
- Model files are loaded with NumPy pickle support enabled. Load only model files from trusted sources.
- Datasets used with FEL contain sensitive attributes. The operator is responsible for the legal basis for processing them, for access control and for retention. `predictions.csv` and the plots should be protected like the input data.
- The container mounts the repository folder, so do not keep unrelated sensitive files in it.

### Documentation

- Tool description: [docs/README.md](./README.md)
- User guide: [User documentation](./User%20documentation.md), [user_guide.pdf](./user_guide.pdf)

## Acknowledgements

The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
