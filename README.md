# Demographic Data Analyzer

A comprehensive Pandas-based tool for analyzing demographic data from the 1994 Adult Census dataset (UCI Machine Learning Repository).

## Overview

This project analyzes census data to answer key demographic questions:

- **Race distribution**: Count of people by race
- **Average age by gender**: Mean age of men in the dataset
- **Education levels**: Percentage with Bachelor's degrees
- **Income correlation**: Salary distribution by education level
- **Work patterns**: Minimum hours worked and high-earner percentages
- **Geographic insights**: Countries with highest percentage of high earners
- **Occupation analysis**: Popular occupations for high earners by country

## Quick Start

### 1. Install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### 2. Get the dataset

Place `adult.data.csv` in the repository root. Download from UCI ML Repository or use:
```python
from ucimlrepo import fetch_ucirepo

adult = fetch_ucirepo(id=2)
# Save features + targets to adult.data.csv
```

### 3. Run the analyzer

```bash
python demographic_data_analyzer.py
```

Output includes:
- Race counts
- Average age of men
- Bachelor's degree percentage
- High-earner percentages by education level
- Minimum work hours and related statistics
- Highest-earning country and occupation in India

### 4. Run tests

```bash
pytest -q
```

## Data Format

Expected CSV columns (standard UCI Adult format):
```
age, workclass, fnlwgt, education, education-num, marital-status, 
occupation, relationship, race, sex, capital-gain, capital-loss, 
hours-per-week, native-country, salary
```

## Project Structure

- `demographic_data_analyzer.py` — Main analysis function
- `test_module.py` — Unit tests
- `requirements.txt` — Python dependencies
- `HOSTING.md` — Deployment guide