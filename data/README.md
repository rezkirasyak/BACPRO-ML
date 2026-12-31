# Data Directory

The training and test sequences used in **BACPRO-ML** are publicly available via Hugging Face Datasets:

* **Dataset:** `neuralbioinfo/bacterial_promoters`
  * **URL:** https://huggingface.co/datasets/neuralbioinfo/bacterial_promoters
  * **Training set:** 223,092 sequences (111,547 promoters + 111,545 non-promoters, 81 bp)
  * **Test set:** 1,864 independent *E. coli* Sigma70 sequences

* **Position Weight Matrices (PWMs):**
  * **RegulonDB v12.0** (Sigma70 -35 and -10 boxes)

Large data files placed in this directory are ignored by `.gitignore`.
