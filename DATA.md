# Data

This project uses the **Supply Chain Dataset** from Kaggle.

- Dataset: https://www.kaggle.com/datasets/amirmotefaker/supply-chain-dataset/data

## Option A — Download manually (simple)

1. Download the dataset from Kaggle.
2. Place the file(s) in:

```
data/raw/
```

> `data/raw/` is git-ignored by default so you don’t accidentally commit the dataset to GitHub.

## Option B — Download via Python (reproducible)

This repo includes a helper script that uses `kagglehub`:

```bash
pip install -r requirements.txt
python -m src.download_data --out_dir data/raw
```

This downloads the Kaggle dataset and copies any CSV files found into `data/raw/`.
