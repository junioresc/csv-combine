# CSV Combine Utility

A Python utility script to combine multiple CSV files containing stock data (AMZN) into a single consolidated file with proper deduplication and sorting.

## Background

This is a utility script similar to one I previously wrote to combine CSV data from different files. The original version had specific methods to handle abnormal unicode character entries.

## Installation

```bash
pip install pandas
```

## Usage

```bash
python combine_csv.py
```

The script will:

- Read all CSV files from the `sample-data/` folder
- Combine them into a single dataset
- Remove duplicate entries based on date
- Sort chronologically
- Save the output to `output/combined_AMZN.csv`

## Data Cleaning Issues & Solutions

During development, I encountered two main data quality issues that required cleaning:

### 1. **Inconsistent DateTime Formats**

**Error:** `ValueError: unconverted data remains when parsing with format "%Y-%m-%d"`

**Problem:** The CSV files contained dates in mixed formats - some with timezone information (`2012-05-21 00:00:00-04:00`) and some without. Pandas' default datetime parser couldn't handle this inconsistency.

**Solution:** Used `pd.to_datetime()` with `format='mixed'` parameter to allow pandas to infer the format for each date entry individually.

### 2. **Mixed Timezone-Aware and Timezone-Naive Datetimes**

**Error:** `TypeError: can't compare offset-naive and offset-aware datetimes`

**Problem:** After parsing, some dates were timezone-aware (had `-04:00` offset) while others were timezone-naive (no timezone info). Python cannot sort or compare these two types of datetime objects together.

**Solution:** Added `utc=True` parameter to `pd.to_datetime()` to normalize all dates to UTC, converting both timezone-aware and timezone-naive datetimes to a consistent UTC format. This allows proper sorting and comparison.

## Final Implementation

```python
# Handle mixed datetime formats and timezones
combined_df['date'] = pd.to_datetime(combined_df['date'], format='mixed', utc=True)
combined_df = combined_df.sort_values('date')
```

## Results

- **Input:** 4 CSV files with 13,052 total rows
- **Output:** 1 consolidated CSV with 6,551 unique rows (after deduplication)
- **Date Range:** May 2012 - July 2025

## CSV Schema

```
date,open,high,low,close,adj_close,volume
```

Example row:

```
2012-05-21 00:00:00-04:00,10.701499938964844,10.99899959564209,10.640999794006348,10.905500411987305,10.905500411987305,71596000
```
