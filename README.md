# BACPRO-ML

An interpretable machine learning model for bacterial Sigma70 promoter prediction enabling rapid, CPU-only antibiotic resistance gene (ARG) screening.

## Overview

BACPRO-ML combines hybrid biological feature engineering (nucleotide composition, GC content, RegulonDB PSSM scores, dinucleotide physicochemical properties, sequence complexity, homopolymers, palindromes, and positional GC encoding) with a 4-model ensemble (**XGBoost**, **LightGBM**, **Random Forest**, and **Logistic Regression**) and **SHAP** explainability.

## Benchmark Results (E. coli Sigma70 Test Set)

| Model | Accuracy | Recall (Sensitivity) | Specificity | MCC | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **ProkBERT-mini (Baseline)** | 0.870 | 0.900 | — | 0.740 | — | — |
| **BACPRO-ML (SoftVote)** | **0.838** | **0.821** | **0.852** | **0.674** | **0.824** | **0.913** |
| XGBoost | 0.837 | 0.818 | 0.854 | 0.672 | 0.823 | 0.911 |
| Stacking | 0.835 | 0.821 | 0.847 | 0.668 | 0.822 | 0.907 |
| LightGBM | 0.829 | 0.809 | 0.847 | 0.656 | 0.814 | 0.909 |
| Logistic Regression | 0.792 | 0.819 | 0.769 | 0.586 | 0.785 | 0.871 |
| Random Forest | 0.790 | 0.765 | 0.813 | 0.578 | 0.772 | 0.865 |

## Data Sources

1. **Bacterial Promoter Sequences (`neuralbioinfo/bacterial_promoters`)**
   - **Link:** https://huggingface.co/datasets/neuralbioinfo/bacterial_promoters
   - **Splits:** `train` (~223k sequences), `test_sigma70` (1.86k sequences), `test_multispecies` (22.6k sequences)
   - **Format:** Parquet / Hugging Face `datasets`

2. **Sigma70 -35 and -10 Box PWMs (RegulonDB v12.0)**
   - **Database:** https://regulondb.ccg.unam.mx
   - **Release Note (v12.0.0):** https://regulondb.ccg.unam.mx/releasesNote/date=2023-10-23&version=12.0.0

## Repository Structure

```text
BACPRO-ML/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   └── README.md           # Dataset download instructions (large files ignored by git)
├── models/                 # Saved model artifacts (ignored by git)
├── scripts/
│   └── push_to_github.sh   # One-step GitHub repo creation & push helper
└── src/
    ├── features.py         # Sequence feature extraction (no debug prints)
    └── train.py            # Base models + SoftVote / Stacking ensemble
```

## Quick Start

```bash
git clone https://github.com/rezkirasyak/BACPRO-ML.git
cd BACPRO-ML
pip install -r requirements.txt
python src/train.py
```

## Citation

If you use this code or methodology, please cite:
> Rasyak, M. R., & Pardamean, B. (2026). *BACPRO-ML: An Interpretable Machine Learning Model for Bacterial Promoter Prediction Enabling Rapid Antibiotic Resistance Gene Detection.* Bina Nusantara University.

## Link

Link: https://ieeexplore.ieee.org/abstract/document/11709982/ < br / >
Link: https://www.scopus.com/pages/publications/105054954545?origin=resultslist
