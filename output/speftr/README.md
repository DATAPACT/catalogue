# SPEFTR: Simple-Parameter-Efficient-Fine-Tuning-Recipe

Powered by

<!--<p align="left">
  <a href="https://www.ijs.si/"><img src="https://www.ijs.si/ijsw/Rubrike?action=AttachFile&do=get&target=000-modra.jpg" alt="Jožef Stefan Institute (JSI) logo" width="220"></a>
</p>-->

<img src="./images/jsi-logo.png" width="200" alt="JSI Logo" />

## **General Description**

SPEFTR is a parameter-efficient fine-tuning pipeline that selects and applies adapters (e.g., LoRA/QLoRA) with quantization to optimize LLMs for domain tasks within the PipelineR.FR.LLM-llm-rag-ops.finetuning stack.

SPEFTR (Simple Parameter-Efficient Fine-Tuning Recipe) provides a lightweight, reproducible implementation of LoRA-based adaptation workflows for Large Language Models (LLMs). Instead of updating all model parameters, the base model remains frozen and only small low-rank adapter matrices are trained. This significantly reduces GPU memory requirements, storage footprint, and overall computational cost.

The repository supports both supervised fine-tuning and reinforcement learning workflows while remaining compatible with the Hugging Face ecosystem (`transformers`, `peft`, `accelerate`, `torch`). The implementation is designed to run efficiently on consumer-grade GPUs.

## **Commercial Information**

| Organisation (s) | License Nature | License |
| ---------------  | -------------- | ------- |
| Jožef Stefan Institute (JSI) | Open Source | BSD-2-Clause |

## **Top Features**

- Parameter-efficient training using LoRA
- Optional QLoRA-style quantization workflows
- Stable hyperparameter recipe
- Supervised Fine-Tuning (SFT) support
- Reinforcement Learning (GRPO) support
- Adapter hot-swapping for multi-task setups
- Hugging Face ecosystem compatibility
- Designed for reproducibility and practical deployment
- Preference optimisation (DPO) with LoRA (`PEDPO`)
- LoRA rank estimator (`speftr.lora_budget`): smallest rank a dataset needs
- Large and MoE models: 4-bit 31B on one 24 GB GPU; gpt-oss-120b split over 2 GPUs
- Multi-GPU: data parallel (torchrun) and model splitting; Slurm templates
- Token-budget batching for long inputs, without silent truncation
- Training metrics file (step time, peak memory, eval results)

## **Architecture**

SPEFTR follows a modular PEFT-based architecture:
Pretrained Transformer Model
↓
LoRA Adapter Injection (q_proj, k_proj, v_proj, o_proj, etc.)
↓
Training Pipeline (SFT or RL)
↓
Adapter Saving / Optional Merge
↓
Deployment / Inference


Key architectural characteristics:

- Base transformer weights remain frozen
- LoRA Adapter Injection (all linear layers: attention, MLP, MoE experts)
- Configurable rank (r, default 8 for SFT, 1 for RL/DPO) and alpha (32)
- Optional quantized workflows (QLoRA-style setups)
- Adapter-only saving or merged model export

---

## **Component Definition**

| Component | Description |
|------------|-------------|
| `PESFT` | Parameter-Efficient Supervised Fine-Tuning pipeline |
| `PERL` | Parameter-Efficient Reinforcement Learning pipeline |
| `PESFTConfig` | Configuration class for supervised fine-tuning |
| `PERLConfig` | Configuration class for reinforcement learning |
| LoRA adapters | Low-rank parameter updates injected into transformer layers |
| GRPO | Group Relative Policy Optimization for lightweight RL training |
| Trainer utilities | Model loading, training, evaluation, and saving |
| `PEDPO` / `PEDPOConfig` | Parameter-Efficient Direct Preference Optimisation (DPO) pipeline and its configuration |
| `speftr.lora_budget` | Estimates the LoRA rank a dataset needs (SFT, classifier SFT, RL, DPO modes) |
| `speftr.chat_markers` | Infers the instruction/response markers from a model's chat template |
| `train_metrics.json` | Metrics written after training: loss, eval, step time, GPU, peak memory |
| Examples | guard, instruct, intent, tldr, text2sql, rgym, prefs, big, gptoss |



## **Expected KPIs**

| What (Types)            | How (Process)                                                                       | Values                                                                                                                                                                        |
| ---------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Task performance KPIs (would show if recipe works) | Primary task metrics - classification (accuracy/F1)| Performance Retention % > 0.9. Acuracy >= 0.6 |
|---|---|---|
| Example | Metric | Before → After |
|---|---|---|
| intent (Banking77, Qwen 3.5 4B) | Accuracy | 0.833–0.868 (LoRA, QLoRA and full fine-tuning within run-to-run spread) |
| text2sql (SmolLM3-3B) | Execution accuracy | 0.633 → 0.835 (SFT) → 0.863 (GRPO) |
| rgym (Qwen3 1.7B) | Task accuracy | 27% → 89% |
| gptoss (gpt-oss-20b) | Reasoning-language compliance | 26% → 100% |
| prefs (OLMo 2 1B, DPO) | RewardBench | 0.701 |
| QLoRA vs bf16 (intent, TL;DR) | Quality / memory | same quality, 23–38% less memory |

## **Screenshots**

<img src="./images/speftr.png" width="800" alt="SPEFTR" />

## **How To Install**

| Project Links                                                            |
| ------------------------------------------------------------------------ |
| **Software GitHub Repository** → JSI SPEFTR `<https://github.com/lrei/simple_peft_recipe>` |
| **Progress GitHub Project** → `<https://github.com/lrei/simple_peft_recipe>`             |

For deploy/access please send an email to Inna Novalija (inna.koval@ijs.si)

### Requirements

- Linux, NVIDIA GPU (tested: RTX 3090 24 GB, A100 40 GB), driver ≥ 580 (CUDA 13)
- Python 3.13 or 3.14
- torch ≥ 2.11, transformers 5.13.1, peft ≥ 0.21, accelerate ≥ 1.15,
  TRL 1.13, unsloth ≥ 2026.9; optional vLLM ≥ 0.26 (RL)

### Software

Core dependencies include:

- torch 
- transformers
- peft  
- accelerate 

### Summary of installation steps

1. Clone the repository  
2. Install dependencies using `uv`  
3. (Optional) Install reinforcement learning extras  

### Detailed steps

```bash
git clone https://github.com/lrei/simple_peft_recipe
cd simple_peft_recipe
uv sync

uv sync --extra rl      # + vLLM for GRPO
uv sync --extra gym     # + reasoning-gym example
```

## **How To Use**

Supervised Fine-Tuning Example
```
from speftr import PESFT, PESFTConfig

config = PESFTConfig(
    model_name_or_path="unsloth/Qwen2.5-0.5B-Instruct",
    lora_r=8,
    lora_alpha=32,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
    per_device_train_batch_size=16,
    learning_rate=2e-4,
    scheduler="constant",
    output_dir="./models/speftr-sft",
)

trainer = PESFT(config)

model, tokenizer = trainer.load_model()
trainer.train(train_dataset, eval_dataset, formatting_fn)
trainer.save_model()
```

## **Other Information**

n/a

## **OpenAPI Specification**

n/a

## **Additional Links**

n/a
