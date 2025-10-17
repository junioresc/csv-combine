import pandas as pd
import os
from pathlib import Path

# Define paths
sample_data_dir = Path("sample-data")
output_dir = Path("output")

# Create output directory if it doesn't exist
output_dir.mkdir(exist_ok=True)

# Get all CSV files from sample-data folder
csv_files = list(sample_data_dir.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files:")
for file in csv_files:
    print(f"  - {file.name}")

# Read and combine all CSV files
dfs = []
for file in csv_files:
    df = pd.read_csv(file)
    dfs.append(df)
    print(f"Loaded {file.name}: {len(df)} rows")

# Concatenate all dataframes
combined_df = pd.concat(dfs, ignore_index=True)
print(f"\nTotal rows before removing duplicates: {len(combined_df)}")

# Remove duplicate rows based on date (keeping first occurrence)
combined_df = combined_df.drop_duplicates(subset=['date'], keep='first')
print(f"Total rows after removing duplicates: {len(combined_df)}")

# Sort by date (handle mixed datetime formats and timezones)
combined_df['date'] = pd.to_datetime(combined_df['date'], format='mixed', utc=True)
combined_df = combined_df.sort_values('date')

# Save to output folder
output_file = output_dir / "combined_AMZN.csv"
combined_df.to_csv(output_file, index=False)

print(f"\n✓ Combined CSV saved to: {output_file}")
print(f"  Date range: {combined_df['date'].min()} to {combined_df['date'].max()}")

