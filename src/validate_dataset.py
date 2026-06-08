from pathlib import Path

import pandas as pd


DATASET_PATH = Path("data/processed/persian_tech_support_dataset.csv")


def validate_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)

    required_columns = ["question", "answer", "category"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    print("Dataset loaded successfully.")
    print(f"Number of samples: {len(df)}")

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate questions:")
    print(df["question"].duplicated().sum())

    print("\nCategories:")
    print(df["category"].value_counts())

    short_answers = df[df["answer"].astype(str).str.len() < 30]

    print("\nVery short answers:")
    print(len(short_answers))

    if len(short_answers) > 0:
        print(short_answers[["question", "answer", "category"]])

    print("\nDataset validation completed.")


if __name__ == "__main__":
    validate_dataset()
