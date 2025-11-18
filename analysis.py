"""
Flipkart Mobile Sales - Analysis Script (Python)
Assumes you exported your Power BI / Excel cleaned dataset to CSV:
  - filename: flipkart_mobiles.csv
Place the CSV in the same folder as this script and run:
  python analysis.py

This script performs basic data cleaning, summary statistics and saves plots to outputs/.
It uses pandas and matplotlib (no seaborn).
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

INPUT_CSV = "flipkart_mobiles.csv"  # update if different
OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

def load_data(path):
    print(f"Loading data from {path} ...")
    df = pd.read_csv(path)
    print("Loaded rows:", len(df))
    return df

def basic_cleaning(df):
    # Example cleaning steps - adjust columns to your dataset
    df = df.copy()
    # Strip whitespace from string columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].astype(str).str.strip()
    # Convert price to numeric if it contains currency symbols
    if 'price' in df.columns:
        df['price'] = df['price'].replace('[\₹,]', '', regex=True).replace('?', pd.NA)
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
    # Convert rating to numeric
    if 'rating' in df.columns:
        df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
    # Drop duplicate rows
    df = df.drop_duplicates().reset_index(drop=True)
    return df

def save_summary(df):
    summary = df.describe(include='all')
    summary.to_csv(os.path.join(OUT_DIR, "summary_statistics.csv"))
    print("Saved summary_statistics.csv")

def top_brands(df, n=10):
    if 'brand' in df.columns:
        top = df['brand'].value_counts().head(n)
        top.to_csv(os.path.join(OUT_DIR, "top_brands.csv"))
        print("Saved top_brands.csv")
        # Plot
        ax = top.plot(kind='bar', title='Top Brands (by count)')
        ax.set_ylabel('Count')
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "top_brands.png"))
        plt.clf()
        print("Saved top_brands.png")

def price_distribution(df):
    if 'price' in df.columns:
        ax = df['price'].dropna().plot(kind='hist', bins=30, title='Price Distribution')
        ax.set_xlabel('Price (INR)')
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "price_distribution.png"))
        plt.clf()
        print("Saved price_distribution.png")

def rating_vs_price(df):
    if 'price' in df.columns and 'rating' in df.columns:
        ax = df.plot.scatter(x='price', y='rating', title='Rating vs Price', figsize=(8,6))
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR, "rating_vs_price.png"))
        plt.clf()
        print("Saved rating_vs_price.png")

def main():
    if not os.path.exists(INPUT_CSV):
        print(f"ERROR: Input CSV {INPUT_CSV} not found. Export your dataset to CSV and place it here.")
        return
    df = load_data(INPUT_CSV)
    df = basic_cleaning(df)
    save_summary(df)
    top_brands(df)
    price_distribution(df)
    rating_vs_price(df)
    print("Analysis complete. Check the outputs/ folder.")

if __name__ == "__main__":
    main()
