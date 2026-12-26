
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "Dataset" / "books_dataset.csv"
CHART_DIR = BASE_DIR / "charts"
REPORT_DIR = BASE_DIR / "Report"

CHART_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE, encoding="utf-8")

print("\n========== DATASET OVERVIEW ==========")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:", df.shape)

print("\nColumn information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.strip()

# Convert Price column to numeric
if "Price" in df.columns:
    df["Price"] = pd.to_numeric(
        df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
        errors="coerce"
    )

print("\n========== CLEANED DATA ==========")
print("\nDataset shape:", df.shape)
print("\nStatistical summary:")
print(df.describe(include="all"))

# Price analysis
if "Price" in df.columns:
    print("\nAverage price:", df["Price"].mean())
    print("Maximum price:", df["Price"].max())
    print("Minimum price:", df["Price"].min())

    # Price distribution chart
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Price"].dropna(), bins=20, kde=True)
    plt.title("Distribution of Book Prices")
    plt.xlabel("Price")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "price_distribution.png")
    plt.close()

# Availability analysis
if "instock" in df.columns:
    plt.figure(figsize=(7, 5))
    df["instock"].value_counts().plot(kind="bar")
    plt.title("Book Availability")
    plt.xlabel("Availability")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "book_availability.png")
    plt.close()

# Top 10 expensive books
if "Price" in df.columns:
    top_books = df.nlargest(10, "Price")

    plt.figure(figsize=(10, 6))
    plt.barh(range(len(top_books)), top_books["Price"])
    plt.title("Top 10 Expensive Books")
    plt.xlabel("Price")
    plt.ylabel("Book")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "top_10_expensive_books.png")
    plt.close()

# Save cleaned dataset
df.to_csv(DATA_FILE.parent / "cleaned_books_dataset.csv", index=False)

# Generate report
with open(REPORT_DIR / "EDA_Report.txt", "w", encoding="utf-8") as file:
    file.write("CODEALPHA - EXPLORATORY DATA ANALYSIS REPORT\n")
    file.write("=" * 50 + "\n")
    file.write(f"Total rows: {df.shape[0]}\n")
    file.write(f"Total columns: {df.shape[1]}\n")
    file.write(f"Duplicate rows remaining: {df.duplicated().sum()}\n")
    file.write("\nMissing values:\n")
    file.write(df.isnull().sum().to_string())
    file.write("\n\nStatistical summary:\n")
    file.write(df.describe(include="all").to_string())

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Charts saved in charts folder.")
print("Report saved in Report folder.")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "Dataset" / "books_dataset.csv"
CHART_DIR = BASE_DIR / "charts"
REPORT_DIR = BASE_DIR / "Report"

CHART_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE, encoding="utf-8")

print("\n========== DATASET OVERVIEW ==========")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:", df.shape)

print("\nColumn information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.strip()

# Convert Price column to numeric
if "Price" in df.columns:
    df["Price"] = pd.to_numeric(
        df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True),
        errors="coerce"
    )

print("\n========== CLEANED DATA ==========")
print("\nDataset shape:", df.shape)
print("\nStatistical summary:")
print(df.describe(include="all"))

# Price analysis
if "Price" in df.columns:
    print("\nAverage price:", df["Price"].mean())
    print("Maximum price:", df["Price"].max())
    print("Minimum price:", df["Price"].min())

    # Price distribution chart
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Price"].dropna(), bins=20, kde=True)
    plt.title("Distribution of Book Prices")
    plt.xlabel("Price")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "price_distribution.png")
    plt.close()

# Availability analysis
if "instock" in df.columns:
    plt.figure(figsize=(7, 5))
    df["instock"].value_counts().plot(kind="bar")
    plt.title("Book Availability")
    plt.xlabel("Availability")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "book_availability.png")
    plt.close()

# Top 10 expensive books
if "Price" in df.columns:
    top_books = df.nlargest(10, "Price")

    plt.figure(figsize=(10, 6))
    plt.barh(range(len(top_books)), top_books["Price"])
    plt.title("Top 10 Expensive Books")
    plt.xlabel("Price")
    plt.ylabel("Book")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "top_10_expensive_books.png")
    plt.close()

# Save cleaned dataset
df.to_csv(DATA_FILE.parent / "cleaned_books_dataset.csv", index=False)

# Generate report
with open(REPORT_DIR / "EDA_Report.txt", "w", encoding="utf-8") as file:
    file.write("CODEALPHA - EXPLORATORY DATA ANALYSIS REPORT\n")
    file.write("=" * 50 + "\n")
    file.write(f"Total rows: {df.shape[0]}\n")
    file.write(f"Total columns: {df.shape[1]}\n")
    file.write(f"Duplicate rows remaining: {df.duplicated().sum()}\n")
    file.write("\nMissing values:\n")
    file.write(df.isnull().sum().to_string())
    file.write("\n\nStatistical summary:\n")
    file.write(df.describe(include="all").to_string())

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Charts saved in charts folder.")
print("Report saved in Report folder.")
