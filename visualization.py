import os
import pandas as pd
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "Data")
OUT_DIR = os.path.join(HERE, "Outputs")
os.makedirs(OUT_DIR, exist_ok=True)

real_file = os.path.join(DATA_DIR, "CodeAlpha_Web_Scraping_Dataset.csv")
sample_file = os.path.join(DATA_DIR, "sample_books_dataset.csv")
data_file = real_file if os.path.exists(real_file) else sample_file
df = pd.read_csv(data_file)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# 1. Distribution of book prices
plt.figure(figsize=(8,5))
df["Price"].dropna().plot(kind="hist", bins=12, edgecolor="black")
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR,"Book_Price_Distribution.png"),dpi=160)
plt.close()

# 2. Number of books in each rating category
rating_order = ["One","Two","Three","Four","Five"]
counts = df["Rating"].value_counts().reindex(rating_order, fill_value=0)
plt.figure(figsize=(8,5))
counts.plot(kind="bar", edgecolor="black")
plt.title("Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR,"Books_by_Rating.png"),dpi=160)
plt.close()

# 3. Stock availability
availability = df["Availability"].value_counts()
plt.figure(figsize=(7,5))
availability.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Book Availability")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR,"Book_Availability.png"),dpi=160)
plt.close()

print("Task 3 completed.")

