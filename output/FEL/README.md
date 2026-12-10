# Fairness Encoding in Logic Tensor Networks (FEL)

## **General Description**
- FEL integrates fairness and accuracy objectives within the Logic Tensor Networks (LTN) framework, where learning is guided by logical axioms rather than direct loss modifications.
- Through classification axioms, the model learns to correctly represent the relationship between features and target labels, ensuring predictive accuracy.
- Fairness axioms introduce constraints that promote statistical parity between sensitive groups, embedding fairness directly into the training process.
- Evaluation combines both perspectives:
    - Fairness is assessed using Statistical Parity Distance (SPD) and Disparate Impact (DI).
    - Performance is measured through overall classification accuracy.

## **Related Compliance aspects**
- Fairness of ML-based decisions

> **Note:** FEL is a research-based tool. It optimises one fairness notion (statistical/demographic parity) and reports fairness metrics. It does **not guarantee** that a model is fair or compliant with any regulation, and its results must be reviewed by a qualified person.

## **Top Features**
- Declarative representation of constraints: no need to modify the loss function
- Compositionality: can be generalised to different fairness definitions
- Actively control the level of fairness
- No need to transpose the definition into a metric

New in release v2.0.0:

- **Use your own dataset**: command-line training and inference on any numeric CSV, set up through a YAML configuration file
- **Fairness on or off**: the fairness axiom can be disabled to train a baseline model for comparison
- **Two inference modes**: evaluation on labelled data, or prediction only on unlabelled data
- **Metric plots**: accuracy, Demographic Parity and Equalized Odds metrics during training, and per-group confusion matrices, selection rates and TPR/FPR
- **Saved outputs**: trained model, predictions (CSV) and plots in the `models/` folder
- **User guide**: [user_guide.pdf](./user_guide.pdf)




## **Setup Instructions**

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


## **Configuration Guide**
The required YAML file need to specify the following parameters:
### Data Configuration
- **target_variable**: Column name containing binary outcomes
- **sensitive_feature**: Column name of the protected attribute
- **labels**:
  - **favourable**: The outcome value to balance fairly across groups
  - **unfavourable**: The other possible outcome value
- **protected_values**:
  - **privileged**: Value(s) marking the privileged group
  - **unprivileged**: Value(s) marking the unprivileged group

### Model Configuration
- **hidden_layer_sizes**: Neural network architecture [list of integers]
- **implies**: LTN fuzzy implication operator:
  - Options: KleeneDienes, Godel, Reichenbach, Goguen, Luk
- **p_mean**: Quantifier aggregation parameter:
  - Options: [1,3,5,7]
- **aggregator_deviation**: Deviation control in aggregator 

### Fairness Configuration
- **enabled**: `true` to train with the fairness axiom, `false` to train a standard classifier (baseline)
- **weight**: Weight of the fairness axiom with respect to the classification axioms. It must be greater than 0 when fairness is enabled. A value of 1 gives fairness and classification axioms equal weight, while 3 gives fairness three times the importance

### Training Configuration
- **epochs**: Number of training iterations

## Understanding "Favourable" and "Unfavourable" Labels

The choice of favourable/unfavourable labels is crucial:
- **Favourable**: The outcome you want to balance fairly across groups
  - Example: loan_approved=1 means "approved"
  - Fairness metrics measure this outcome's distribution
- **Unfavourable**: The alternative outcome
  - Not directly balanced by fairness constraints

## **Commercial Information**

| Organisation (s) | License Nature | License |
|------------------|----------------|---------|
| University of Milano-Bicocca (datAI Lab) | Open Source | Apache-2.0 |

## **Expected KPIs**

|What (types)|How(Process)|Values|
|------------|------------|------|
|Capacity to mitigate bias| Using SOTA benchmarks such as Adult, COMPAS, German (partially published in ECAI2023 + updates from G. Greco thesis + replication) |We improve fairness by at least 10%, with at most a 5% drop in performance. Measures: Accuracy; Accuracy at Statistical Parity Difference (SDI) cutoffs: Accuracy at Disparate Impact (DI) cutoffs. Targets: as or better than in ECAI paper|
 Capacity to mitigate bias|	 Using a benchmark from a project business case (e.g., AUTH)| To be defined for the business case|

## **Related Project Links**
| Project Links |
| ------------- | 	
| Software GitHub Repository --> [github.com/unimib-datAI/FEL](https://github.com/unimib-datAI/FEL)
| Current release --> [v2.0.0](https://github.com/unimib-datAI/FEL/releases/tag/v2.0.0) (end of year 2)
| Release notes --> [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md), [2nd Year Release Summary](./2nd%20Year%20Release%20Summary.md)
| User documentation --> [User documentation](./User%20documentation.md)


## **Cite this Work**

Greco, G., Alberici, F., Palmonari, M., & Cosentini, A. (2023).
Declarative Encoding of Fairness in Logic Tensor Networks.
Frontiers in Artificial Intelligence and Applications, 372, 908–915.
IOS Press BV.
https://boa.unimib.it/bitstream/10281/462523/1/Greco-2023-ECAI-VoR.pdf