#!/usr/bin/env bash
set -euo pipefail

git init -b main
git add .
git commit -m "Initial commit: BACPRO-ML interpretable stacking ensemble for bacterial Sigma70 promoter prediction"

gh repo create rezkirasyak/BACPRO-ML --public \
  --description "BACPRO-ML: An Interpretable Machine Learning Model for Bacterial Promoter Prediction Enabling Rapid Antibiotic Resistance Gene Detection" \
  --source=. --remote=origin --push
