"""Download the Kaggle dataset used by this project.

Usage:
  python -m src.download_data --out_dir data/raw
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import kagglehub


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out_dir", type=str, default="data/raw")
    parser.add_argument("--dataset", type=str, default="amirmotefaker/supply-chain-dataset")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    path = Path(kagglehub.dataset_download(args.dataset))
    csv_files = sorted(path.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in downloaded dataset folder: {path}")

    for src in csv_files:
        dst = out_dir / src.name
        shutil.copy(src, dst)
        print(f"Copied: {dst}")

    print(f"Downloaded to: {path}")
    print(f"Done. CSV file(s) available in: {out_dir}")


if __name__ == "__main__":
    main()
