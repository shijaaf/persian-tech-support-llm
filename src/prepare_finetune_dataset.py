import json
from pathlib import Path

import pandas as pd


DATASET_PATH = Path("data/processed/persian_tech_support_dataset.csv")
OUTPUT_DIR = Path("data/processed")
OUTPUT_PATH = OUTPUT_DIR / "finetune_dataset.jsonl"


def build_instruction(row):
    category = row["category"]

    if category == "git":
        return "به سوال کاربر درباره Git به زبان فارسی، دقیق و آموزشی پاسخ بده."

    if category == "python":
        return "به سوال کاربر درباره Python به زبان فارسی، دقیق و آموزشی پاسخ بده."

    if category == "windows":
        return "به سوال کاربر درباره خطاهای ویندوز و محیط توسعه به زبان فارسی پاسخ بده."

    return "به سوال فنی کاربر به زبان فارسی، ساده و مرحله‌به‌مرحله پاسخ بده."


def prepare_finetune_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}. "
            "First run: python src/build_dataset.py"
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = {"question", "answer", "category"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns in dataset: {missing_columns}")

    records = []

    for _, row in df.iterrows():
        item = {
            "instruction": build_instruction(row),
            "input": str(row["question"]).strip(),
            "output": str(row["answer"]).strip(),
        }
        records.append(item)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Fine-tuning dataset created: {OUTPUT_PATH}")
    print(f"Number of samples: {len(records)}")
