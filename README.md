# Supply Chain Analysis (Python)

An exploratory supply chain analytics project using Fashion and Beauty supply chain data from a startup to uncover trends, bottlenecks, and operational insights.

## What’s inside

- Notebook workflow for cleaning, analysis, and visualisation
- Small helper scripts to download the dataset and sanity-check inputs

## Repo structure

```
.
├── notebooks/
│   └── supply_chain_analysis.ipynb
├── src/
│   ├── download_data.py
│   └── quickcheck.py
├── data/
│   └── raw/                # dataset goes here (git-ignored)
├── reports/
│   └── figures/
├── DATA.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Data

Place the dataset CSV(s) in:

```
data/raw/
```

Or download via Python:

```bash
python -m src.download_data --out_dir data/raw
```

(See `DATA.md`.)

## Run

Open the notebook:

- `notebooks/supply_chain_analysis.ipynb`

Optional quick check:

```bash
python -m src.quickcheck --data data/raw/<your_file>.csv
```

## Portfolio write-up (problem → approach → result)

**Problem:** Supply chain performance depends on many moving parts (demand, inventory, lead times, logistics). The goal is to identify patterns and drivers that impact efficiency and service.

**Approach:** Clean and validate the dataset, explore key KPIs with visualisations, and segment/compare performance across relevant categories (e.g., product, supplier, region, shipping mode).

**Result:** A clear, reproducible analysis workflow that highlights actionable insights and forms a foundation for next steps like forecasting, anomaly detection, and optimisation.

---

## Credits & References

- **Dataset:** Supply Chain Dataset (Kaggle)  
  https://www.kaggle.com/datasets/amirmotefaker/supply-chain-dataset/data

- **Tutorial reference:** AmanXAI — *Supply Chain Analysis using Python*  
  https://amanxai.com/2023/04/03/supply-chain-analysis-using-python/
