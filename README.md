# Flipkart Mobile Sales Analysis

This repository contains the Flipkart Mobile Sales Analysis project (Excel + Power BI).

## What I used
- Microsoft Excel (data cleaning and pivot analysis)
- Microsoft Power BI (interactive dashboard)
- Optional: Python script for reproducible analysis and charts (see `analysis.py`)

## How to prepare files for this repo
1. From Power BI Desktop, export the dataset or the cleaned table to CSV:
   - In Power BI Desktop -> Transform data -> Right-click table -> Copy Table / or use Export from visual to CSV.
   - Save the exported CSV as `flipkart_mobiles.csv` in the repository root.

2. Add your Power BI file (`.pbix`) to the repo (if the file is <100 MB). If the PBIX is large, upload it to Google Drive and add the share link in `README.md`.

## Files in this repository
- `flipkart_mobiles.csv` (exported dataset) — *not included here*
- `Flipkart Mobiles Data Analysis.pbix` (Power BI file) — optionally upload
- `analysis.py` — Python script to reproduce basic analysis and generate charts
- `images/` — screenshots of the Power BI dashboard (recommended)
- `README.md` — project description

## How to run the Python analysis (optional)
1. Ensure Python 3.x is installed.
2. Install dependencies:
   ```bash
   pip install pandas matplotlib
   ```
3. Put `flipkart_mobiles.csv` in the same folder and run:
   ```bash
   python analysis.py
   ```
Outputs (summary CSVs and PNG charts) will be saved in the `outputs/` folder.

## Project Link
Add this repo link to your resume after uploading: `https://github.com/<yourusername>/flipkart-mobile-sales`

