# Task_01_Descriptive_Stats

## Descriptive Statistics with Pure Python and Pandas

## Project Overview

This project explores and summarizes a real-world dataset of Facebook political advertisements related to the **2024 United States Presidential election**.

The goal of this task is to compute descriptive statistics using **two independent approaches**:

1. **Pure Python implementation** using only the standard library
2. **Pandas-based implementation** using the industry-standard data analysis library

Both implementations analyze the same dataset and produce equivalent statistical summaries. The results are then compared to understand the differences between manual statistical computation and library-driven data analysis.

This project demonstrates fundamental data science skills including:

- dataset exploration
- missing value analysis
- type inference
- descriptive statistics computation
- categorical frequency analysis
- comparison of analytical approaches
- interpretation of real-world data patterns

---

## Dataset

The dataset contains Facebook advertisements referencing **U.S. presidential candidates during the 2024 election cycle**.

Each row represents an individual ad purchase and includes metadata such as:

- ad creation time
- sponsoring page
- estimated audience size
- message type indicators
- issue topic indicators
- advertising spend ranges

Dataset size:

- **Rows:** 246,745
- **Columns:** 40

### Dataset Source

Dataset provided by course instructor.

Google Drive link:
https://drive.google.com/file/d/1gvtvX8fATFrrzraPmTSf205U8u3JExUR/view

### Important

The dataset **is not included in this repository** to keep the project lightweight and reproducible.

Download the CSV file from the link above and place it in the project directory with the following filename:

```
fb_ads_president_scored_anon 2.csv
```

---

## Project Structure

```
Task_01_Descriptive_Stats
│
├── pure_python_stats.py
├── pandas_stats.py
├── visualizations.py
│
├── README.md
├── FINDINGS.md
├── COMPARISON.md
├── requirements.txt
```

---

## Scripts

### pure_python_stats.py

Implements descriptive statistics using **only Python's standard library**.

Functions include:

- CSV loading with `csv`
- missing value detection
- column type inference
- manual computation of mean, median, standard deviation
- categorical frequency analysis
- dataset-level summaries

This implementation demonstrates how statistical calculations work without relying on external libraries.

---

### pandas_stats.py

Performs the same analysis using **Pandas**.

Key functionality includes:

- `DataFrame.info()` for structure inspection
- `DataFrame.describe()` for numeric summaries
- missing value counts and percentages
- categorical frequency analysis
- verification of results against the pure Python implementation

This version highlights the efficiency and productivity advantages of modern data analysis libraries.

---

### visualizations.py (Bonus)

Generates exploratory visualizations including:

- top advertisers by ad volume
- ad creation timeline
- topic distribution across ads
- message type distribution

These plots help reveal patterns that are not immediately visible from summary statistics.

---

## How to Run

### 1 Install dependencies

```
python3 -m pip install -r requirements.txt
```

### 2 Place the dataset

Download the dataset and place the file in the project directory:

```
fb_ads_president_scored_anon 2.csv
```

### 3 Run Pure Python analysis

```
python3 pure_python_stats.py
```

### 4 Run Pandas analysis

```
python3 pandas_stats.py
```

### 5 Run visualizations (optional)

```
python3 visualizations.py
```

---

## Summary of Findings

Initial analysis reveals several key patterns:

- The dataset contains **very low missing data**, concentrated in three columns.
- Advertising activity spans from **July 2021 through November 2024**, indicating sustained campaign messaging.
- A **small number of political pages produce a large share of advertisements**, suggesting concentrated campaign activity.
- **Call-to-action and advocacy messaging dominate**, reflecting strategies aimed at mobilizing audiences rather than purely informational messaging.

A detailed narrative analysis can be found in **FINDINGS.md**.

---

## Comparison of Analytical Approaches

Both implementations produced consistent descriptive statistics.

Key observations:

- Pure Python required manual handling of missing values, type detection, and statistical calculations.
- Pandas simplified the analysis using built-in methods and significantly reduced code complexity.
- Writing the manual implementation helped reveal data structure challenges such as range-encoded numeric fields.

A detailed comparison is documented in **COMPARISON.md**.

---

## Requirements

Dependencies required for this project:

```
pandas
matplotlib
seaborn
```

Install them with:

```
pip install -r requirements.txt
```

---

## Author

Pavan Kumar
Master’s in Information Systems
Syracuse University
