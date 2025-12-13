# Northwind BI Project

A business intelligence solution built on the Northwind database. This project extracts data from SQL Server and Microsoft Access, transforms it into a star schema, and provides analytical dashboards.

## Project Structure

```
Bi-Northwind-project/
├── data/
│   ├── raw/          # Extracted CSV files from source databases
│   ├── staging/      # Intermediate transformed data
│   └── warehouse/    # Final star schema tables
├── notebooks/
│   ├── exploration.ipynb        # Data exploration and quality analysis
│   └── dashboard_analysis.ipynb # Analytical dashboards and KPIs
├── scripts/
│   ├── extract_data.py     # Extract from SQL Server and Access
│   ├── transform_data.py   # Build (Cleaninf & merging) data from /row dimensions and fact tables
│   └── load_dwh.py         # Load into data warehouse  "dimensions and fact tables"
├── figures/          # Generated charts and visualizations
└── reports/          # Output reports
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Microsoft Access Database Engine (for Access files)
- SQL Server connection (optional, CSV exports provided)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/Bi-Northwind-project.git
cd Bi-Northwind-project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Project

**Step 1: Data Extraction**

Raw data is already provided in `data/raw/`. If you need to re-extract:
```bash
python scripts/extract_data.py
```

**Step 2: Data Exploration**

Open the exploration notebook to understand the data:
```bash
jupyter notebook notebooks/exploration.ipynb
```

This notebook covers:
- Initial data overview
- Descriptive statistics
- Missing values and anomalies detection
- Variable relationships
- Basic visualizations

**Step 3: Data Transformation**

Transform raw data into star schema:
```bash
python scripts/transform_data.py
```

**Step 4: Dashboard Analysis**

Run the analytical dashboard:
```bash
jupyter notebook notebooks/dashboard_analysis.ipynb
```

## Data Model

The project uses a star schema with:

- **Fact Table**: FactSales (orders, quantities, amounts)
- **Dimensions**: DimCustomer, DimEmployee, DimProduct, DimDate

## Key Features

- Sales analysis by customer, employee, and product
- Delivery status tracking
- Time-based trend analysis
- Order performance metrics

## Requirements

See `requirements.txt` for the full list. Main dependencies:
- pandas, numpy (data processing)
- matplotlib, seaborn (visualization)
- sqlalchemy, pyodbc (database connections)
- jupyter (notebooks)

## Notes

- Raw data files are CSV exports from Northwind database
- Access files require the Access Database Engine driver
- All notebooks can run independently using the CSV files

## License

This project is for educational purposes.