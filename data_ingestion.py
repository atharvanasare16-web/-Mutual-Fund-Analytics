import pandas as pd
import os

# Dataset folder path
folder_path = r"C:\Users\DELL\Downloads\mutualfund\Bluestock_MF_Datasets"

# Get all CSV files
csv_files = [file for file in os.listdir(folder_path) if file.endswith(".csv")]

# Store datasets
datasets = {}

print("=" * 80)
print("DATA INGESTION REPORT")
print("=" * 80)

for file in csv_files:
    file_path = os.path.join(folder_path, file)

    try:
        df = pd.read_csv(file_path)

        datasets[file] = df

        print("\n" + "=" * 60)
        print(f"Dataset: {file}")

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nSummary Statistics:")
        try:
            print(df.describe())
        except:
            print("No numeric columns available.")

    except Exception as e:
        print(f"\nError reading {file}: {e}")

print("\n" + "=" * 80)
print("DATASET SUMMARY")
print("=" * 80)

print(f"\nTotal CSV Files Loaded: {len(datasets)}")

print("\nFiles Loaded:")
for file in datasets.keys():
    print("-", file)

# OPTIONAL AMFI VALIDATION
print("\n" + "=" * 80)
print("AMFI VALIDATION")
print("=" * 80)

fund_master = None
nav_history = None

for file, df in datasets.items():

    cols = [col.lower() for col in df.columns]

    if "scheme_code" in cols:
        if fund_master is None:
            fund_master = df
        elif nav_history is None:
            nav_history = df

if fund_master is not None and nav_history is not None:

    try:
        master_codes = set(fund_master["scheme_code"])

        nav_codes = set(nav_history["scheme_code"])

        missing_codes = master_codes - nav_codes

        print(f"Total Fund Master Codes: {len(master_codes)}")
        print(f"Total NAV Codes: {len(nav_codes)}")
        print(f"Missing Codes: {len(missing_codes)}")

    except Exception as e:
        print("Could not validate scheme codes.")
        print(e)

else:
    print("Fund Master or NAV History dataset not identified automatically.")
    print("Check dataset names and scheme_code column manually.")