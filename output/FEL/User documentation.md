# FEL – User documentation (v2.0.0)

## User guide
The step-by-step guide to preparing data, configuring FEL, training and running inference is in **[user_guide.pdf](./user_guide.pdf)**. It uses the COMPAS dataset (predicting reoffending within two years) as a running example.

## Quick reference

| Task | Command (inside the container, from the repository root) |
| ---- | ------- |
| Train | `python src/training.py --config ./config.yaml --dataset ./datasets/compas.csv` |
| Evaluate on labelled data | `python src/inference.py --config ./config.yaml --dataset <data.csv> --model ./models/kb.npz` |
| Predict on unlabelled data | `python src/inference.py --config ./config.yaml --dataset <data.csv> --model ./models/kb.npz --no-gt` |

With `--no-gt`, the CSV must not contain the target column. Use the same columns, in the same order, and the same preprocessing and configuration as for training.

## More information
- Installation, configuration fields and outputs: [tool description](./README.md)
- Limitations and data handling: [2nd Year Technical Release](./2nd%20Year%20Technical%20Release.md)
- Source code: [https://github.com/unimib-datAI/FEL](https://github.com/unimib-datAI/FEL)
- Method: Greco, G., Alberici, F., Palmonari, M., & Cosentini, A. (2023). [Declarative Encoding of Fairness in Logic Tensor Networks](https://boa.unimib.it/bitstream/10281/462523/1/Greco-2023-ECAI-VoR.pdf).
