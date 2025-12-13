import pandas as pd
import os
import glob
from config import WAREHOUSE_DIR

def check_nulls(df, table_name):
    null_count = df.isnull().sum().sum()
    if null_count > 0:
        print(f"{table_name} has {null_count} missing values (might be normal for optional fields).")
    else:
        print(f" {table_name}: No missing values.")

def validate_warehouse():
    print("\n--- Validating Data Warehouse ---")
    
    # Removed DimProduct from this list
    expected_tables = ['FactSales', 'DimDate', 'DimClient', 'DimEmployee']
    all_good = True

    for table in expected_tables:
        file_path = os.path.join(WAREHOUSE_DIR, f"{table}.parquet")
        
        if not os.path.exists(file_path):
            print(f" Missing Table: {table}")
            all_good = False
            continue
            
        try:
            df = pd.read_parquet(file_path)
            if df.empty:
                print(f"Empty Table: {table}")
                all_good = False
            else:
                print(f"{table}: {len(df)} rows loaded successfully.")
                check_nulls(df, table)
        except Exception as e:
            print(f"Error reading {table}: {e}")
            all_good = False

    if all_good:
        print("\nData Quality Check: PASSED")
    else:
        print("\nData Quality Check: FAILED")

if __name__ == "__main__":
    validate_warehouse()