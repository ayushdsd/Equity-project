# Equity Market & Company Analysis Project

A comprehensive equity research and financial modeling project for analyzing Indian companies. This project includes tools for data collection, standardization, and analysis, along with a complete Excel template for financial modeling.

## Overview

This project provides a complete framework for equity research analysis, including:
- **Data Collection**: Automated price data download from Yahoo Finance
- **Data Standardization**: Tools to clean and format financial data
- **Financial Modeling**: Excel template with dashboards and company sheets
- **Investment Analysis**: 1-page memos for each company

## What You Get

### Excel Template (`Equity_Analysis_Template.xlsx`)
- **Universe Dashboard**: Overview of all companies with key metrics (CAGR, margins, P/E)
- **Per-Company Sheets**: Detailed financials with historical data, ratio formulas, and trend charts
- **Research Notes Section**: Space to document investment thesis and analysis

### Python Scripts
- **`download_prices.py`**: Downloads daily price history from Yahoo Finance
- **`clean_financials.py`**: Standardizes and cleans financial CSV files to match Excel template format

### Analysis Memos
- Professional 1-page investment analysis for each company covering:
  - Investment Thesis
  - Key Drivers
  - Catalysts
  - Risks
  - Key Metrics

## Project Structure

```
equity_project/
├── Equity_Analysis_Template.xlsx    # Excel template with dashboards
├── README.md                         # This file
├── src/
│   ├── download_prices.py           # Download price data from Yahoo Finance
│   └── clean_financials.py          # Standardize financial CSV files
├── data/
│   ├── raw/                          # Raw price data CSV files
│   └── clean/                        # Cleaned, standardized CSV files
└── analysis/                          # Investment analysis memos
    ├── TCS_Analysis.md
    ├── Infosys_Analysis.md
    ├── HCLTech_Analysis.md
    ├── Hindustan_Unilever_Analysis.md
    ├── ITC_Analysis.md
    └── Titan_Analysis.md
```

## Quick Start

### Prerequisites
```bash
pip install pandas yfinance openpyxl
```

### Step 1: Download Price Data
Download historical price data for your companies:
```bash
python src/download_prices.py --tickers "TCS.NS,INFY.NS,HCLTECH.NS" --start 2021-01-01 --outdir data/raw
```

### Step 2: Prepare Financial Data
Create CSV files with financial statement data. The CSV should have columns like:
- `year`, `revenue`, `cogs`, `opex`, `da`, `interest`, `tax`, `pat`, `shares_cr`, `price`

Example (`data/raw/company_financials.csv`):
```csv
year,revenue,cogs,opex,da,interest,tax,pat,shares_cr,price
2021,50000,30000,8000,2000,500,3000,6500,100,250
2022,55000,33000,8500,2200,600,3200,7500,100,280
2023,60000,36000,9000,2400,700,3500,8400,100,300
```

### Step 3: Clean and Standardize Data
Process your financial CSV to match the Excel template format:
```bash
python src/clean_financials.py --in data/raw/company_financials.csv --out data/clean/Company.csv
```

**Output format:** `Year, Revenue, COGS, Opex, D&A, Interest, EBIT, PBT, Tax, PAT, Shares_Cr, Price`

The script will:
- Normalize column names (case-insensitive, handles spaces/underscores)
- Map columns to standard names
- Calculate missing fields (EBIT, PBT) if components are available
- Sort by year and output standardized CSV

### Step 4: Import to Excel
1. Open `Equity_Analysis_Template.xlsx`
2. Navigate to the company sheet
3. Copy/paste or link data from `data/clean/Company.csv`
4. Verify formulas and charts update correctly

### Step 5: Write Analysis
Create investment analysis memos in the `analysis/` folder following the template format.

## Script Documentation

### download_prices.py

Downloads daily price history for one or more tickers from Yahoo Finance.

**Usage:**
```bash
python src/download_prices.py --tickers "TICKER1,TICKER2" --start YYYY-MM-DD --outdir OUTPUT_DIR
```

**Arguments:**
- `--tickers` (required): Comma-separated list of ticker symbols (e.g., "TCS.NS,INFY.NS")
- `--start` (optional): Start date in YYYY-MM-DD format (default: "2021-01-01")
- `--outdir` (optional): Output directory for CSV files (default: "data/raw")

**Example:**
```bash
python src/download_prices.py --tickers "TCS.NS,INFY.NS,HCLTECH.NS" --start 2021-01-01 --outdir data/raw
```

**Output:** CSV files named `{TICKER}_prices.csv` in the output directory with columns: Date, Open, High, Low, Close, Volume

### clean_financials.py

Standardizes financial CSV files to match the Excel template format.

**Usage:**
```bash
python src/clean_financials.py --in INPUT_FILE --out OUTPUT_FILE
```

**Arguments:**
- `--in` (required): Input CSV file path
- `--out` (required): Output CSV file path

**Features:**
- Normalizes column names (handles case, spaces, underscores)
- Maps common column name variations to standard names
- Calculates EBIT and PBT if components are available
- Ensures all required columns are present
- Sorts data by year

**Supported Input Column Names:**
- Year: `year`, `Year`, `YEAR`
- Revenue: `revenue`, `Revenue`, `total_revenue`
- COGS: `cogs`, `COGS`, `cost_of_revenue`
- Opex: `opex`, `Opex`, `operating_expenses`
- D&A: `da`, `D&A`, `depreciation`, `amortization`
- Interest: `interest`, `Interest`, `interest_expense`
- Tax: `tax`, `Tax`, `tax_provision`
- PAT: `pat`, `PAT`, `net_income`, `profit_after_tax`
- Shares: `shares_cr`, `Shares_Cr`, `shares` (in crores)
- Price: `price`, `Price`, `stock_price`

**Example:**
```bash
python src/clean_financials.py --in data/raw/tcs_financials.csv --out data/clean/TCS.csv
```

## Data Format

### Required Output Columns

The cleaned CSV files must have these columns in this order:
1. **Year** - Fiscal year (integer)
2. **Revenue** - Total revenue
3. **COGS** - Cost of goods sold
4. **Opex** - Operating expenses
5. **D&A** - Depreciation & Amortization
6. **Interest** - Interest expense
7. **EBIT** - Earnings before interest and tax (calculated if missing)
8. **PBT** - Profit before tax (calculated if missing)
9. **Tax** - Tax provision
10. **PAT** - Profit after tax / Net income
11. **Shares_Cr** - Shares outstanding (in crores)
12. **Price** - Stock price (year-end or average)

## Analysis Memos

Each analysis memo follows a standard format:

1. **Investment Thesis**: Core investment argument (2-3 sentences)
2. **Key Drivers**: Main factors driving business performance (4-6 points)
3. **Catalysts**: Potential positive developments (4-6 points)
4. **Risks**: Key risks and concerns (4-6 points)
5. **Key Metrics**: Summary of latest financial metrics

**Template Location:** `analysis/` folder

## Important Notes

- **Data Accuracy**: The Excel template contains sample placeholder data. Replace with real values from:
  - Annual reports
  - Investor presentations
  - Exchange filings (BSE/NSE)
  - Company websites

- **Disclaimer**: All analysis and writeups should include: *Educational project. Not investment advice.*

- **Data Sources**: 
  - Price data: Yahoo Finance (via yfinance library)
  - Financial data: Manual entry from company filings (recommended) or financial data providers

- **Verification**: Always verify automated data against official company sources before making investment decisions.

## Troubleshooting

### yfinance Installation Issues
```bash
pip install --upgrade yfinance
```

### Missing Columns Error
Ensure your input CSV has at least: `year`, `revenue`, `cogs`, `opex`, `da`, `interest`, `tax`, `pat`, `shares_cr`, `price`

### Excel Template Not Updating
- Check that data is pasted in the correct rows (starting from row 5)
- Verify column order matches the template
- Ensure formulas reference the correct cells

## Example Workflow

1. **Select Companies**: Choose 6-10 companies for analysis (e.g., TCS, Infosys, HCLTech, HUL, ITC, Titan)

2. **Download Prices**:
   ```bash
   python src/download_prices.py --tickers "TCS.NS,INFY.NS,HCLTECH.NS,HINDUNILVR.NS,ITC.NS,TITAN.NS" --start 2021-01-01
   ```

3. **Prepare Financial Data**: 
   - Collect financial data from annual reports
   - Create CSV files in `data/raw/` with standardized column names

4. **Clean Data**:
   ```bash
   python src/clean_financials.py --in data/raw/tcs_financials.csv --out data/clean/TCS.csv
   # Repeat for each company
   ```

5. **Import to Excel**: Copy cleaned data into respective company sheets

6. **Analyze**: Review financials, calculate ratios, identify trends

7. **Write Memos**: Create investment analysis memos in `analysis/` folder

## License

This is an educational project. Use at your own discretion.


**Last Updated:** January 2026  
**Disclaimer:** *Educational project. Not investment advice.*
