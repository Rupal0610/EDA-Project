import pandas as pd

# Dataset Load
df = pd.read_csv("quotes.csv")

# First 5 Rows
print("First 5 Rows:")
print(df.head())

# Dataset Info
print("\nDataset Info:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Total Records
print("\nTotal Records:")
print(len(df))

# Unique Authors
print("\nUnique Authors:")
print(df["Author"].nunique())

print("\nTop Authors:")
print(df["Author"].value_counts())

top_author = df["Author"].value_counts().idxmax()
quote_count = df["Author"].value_counts().max()

print("Author with the most quotes:", top_author)
print("Number of quotes:", quote_count)

print("Duplicate Records:", df.duplicated().sum())