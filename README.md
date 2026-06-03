# Business Activity Trends — Europe

This repository contains a preprocessing pipeline for the `Facebook Business Activity Trends during Crisis` dataset, with a focus on European business activity trends during crisis periods.

## Project Overview

- `preprocessing.ipynb`: Main preprocessing notebook.
  - Loads raw CSV files from `dataset/`
  - Detects and reports missing values and data quality issues
  - Cleans and standardizes columns
  - Filters the dataset for Europe-centered trends
  - Produces a cleaned output CSV in `dataset/processed_dataset/`

- `analysis.ipynb`: Notebook for follow-up analysis and visualization (not modified here).
- `methods.py`: Helper functions for finding and loading dataset files.

## Dataset

- Raw input is stored in `dataset/`
- The example dataset file included is:
  - `business-activity-trends-flooding-central-eastern-europe-20240916-20241013.csv`
- Cleaned output is saved to:
  - `dataset/processed_dataset/cleaned_business_trends.csv`

## Installation

1. Create and activate a Python environment.
2. Install required packages:

```bash
pip install pandas numpy matplotlib seaborn
```

## How to Use

1. Open `preprocessing.ipynb` in Jupyter Lab / Jupyter Notebook.
2. Run the notebook cells from top to bottom.
3. Verify the cleaned output appears in `dataset/processed_dataset/`.

If you want to switch to a different raw dataset file, update the notebook search list.

## Notes

- The preprocessing pipeline is built to be adaptable: you can extend it to handle other regions by updating the dataset search terms.
- The repository is primarily organized around ETL and data cleaning for the humanitarian business trends dataset.

## Source

- `https://data.humdata.org/dataset/facebook-business-activity-trends-during-crisis`
