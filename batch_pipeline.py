import pandas as pd
from pathlib import Path

print("Starting Student Batch Data Pipeline...")

folder = Path(__file__).resolve().parent

df = pd.read_csv(folder / "students_data.csv")

print("\nData Ingestion Completed!")
print(df)

print("\nTotal Records Before Cleaning:", len(df))


duplicates = df.duplicated(subset=["id"]).sum()

print("\nDuplicates Found:", duplicates)

df = df.drop_duplicates(subset=["id"]).copy()

df = df.dropna()

df["fee_percentage"] = pd.to_numeric(
    df["fee_percentage"],
    errors="coerce"
)

df = df.dropna(subset=["fee_percentage"])

df["fee_percentage"] = df["fee_percentage"].round(2)

print("\nData Transformation Completed!")

print("\nCleaned Student Data:")
print(df)

df.to_csv(
    folder / "cleaned_students.csv",
    index=False
)

print("\nData Storage Completed!")
print("Total Students:", len(df))
print("Batch Pipeline Executed Successfully!")