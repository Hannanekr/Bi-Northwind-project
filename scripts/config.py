import os

# Database Settings
SERVER_NAME = r'.\SQLEXPRESS'  # Update if your server name is different
DATABASE_NAME = 'Northwind'
DRIVER = 'ODBC Driver 17 for SQL Server'
TRUSTED_CONNECTION = 'yes'

# Access Database Name
ACCESS_FILE_NAME = 'Northwind 2012.accdb'

# --- Project Paths ---
# This automatically finds your project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

# Full path to Access DB
ACCESS_DB_PATH = os.path.join(DATA_DIR, ACCESS_FILE_NAME)

# Data Subfolders (These are required by the scripts)
RAW_DIR = os.path.join(DATA_DIR, 'raw')
STAGING_DIR = os.path.join(DATA_DIR, 'staging')   
WAREHOUSE_DIR = os.path.join(DATA_DIR, 'warehouse')