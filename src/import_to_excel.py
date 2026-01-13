import pandas as pd
import openpyxl
from pathlib import Path

# Mapping of CSV filenames to Excel sheet names
COMPANY_MAPPING = {
    'TCS.csv': 'TCS',
    'Infosys.csv': 'Infosys',
    'HCLTech.csv': 'HCLTech',
    'Hindustan_Unilever.csv': 'Hindustan Unilever',
    'ITC.csv': 'ITC',
    'Titan.csv': 'Titan'
}

# Column order in Excel (matching row 5)
EXCEL_COLUMNS = ['Year', 'Revenue', 'COGS', 'Opex', 'D&A', 'Interest', 'EBIT', 'PBT', 'Tax', 'PAT', 'Shares_Cr', 'Price']

def convert_to_crores(value):
    """Convert value from rupees to crores (divide by 10,000,000)."""
    if pd.isna(value) or value is None or value == '':
        return None
    try:
        return float(value) / 10_000_000
    except (ValueError, TypeError):
        return None

def import_company_data(excel_file, csv_file, sheet_name):
    """Import a single company's CSV data into Excel."""
    # Read CSV
    df = pd.read_csv(csv_file)
    
    # Convert all financial columns (except Year, Shares_Cr, Price) from rupees to crores
    financial_cols = ['Revenue', 'COGS', 'Opex', 'D&A', 'Interest', 'EBIT', 'PBT', 'Tax', 'PAT']
    for col in financial_cols:
        if col in df.columns:
            df[col] = df[col].apply(convert_to_crores)
    
    # Price is already in rupees, keep as is (or convert if needed - check Excel format)
    # Shares_Cr is already in crores, keep as is
    
    # Open Excel workbook
    wb = openpyxl.load_workbook(excel_file)
    
    if sheet_name not in wb.sheetnames:
        print(f"[WARN] Sheet '{sheet_name}' not found in Excel. Skipping {csv_file.name}")
        wb.close()
        return False
    
    ws = wb[sheet_name]
    
    # Data starts at row 7 (row 5 is headers, row 6 is empty)
    start_row = 7
    
    # Clear existing data (rows 7-20 to be safe)
    for row in range(start_row, 21):
        for col in range(1, 13):  # Columns A-L
            ws.cell(row=row, column=col, value=None)
    
    # Write data
    for idx, row_data in df.iterrows():
        excel_row = start_row + idx
        
        # Write Year
        ws.cell(row=excel_row, column=1, value=int(row_data['Year']) if pd.notna(row_data['Year']) else None)
        
        # Write financial data (columns 2-11)
        for col_idx, col_name in enumerate(EXCEL_COLUMNS[1:], start=2):
            value = row_data.get(col_name)
            if pd.notna(value) and value != '':
                ws.cell(row=excel_row, column=col_idx, value=float(value))
            else:
                ws.cell(row=excel_row, column=col_idx, value=None)
    
    wb.save(excel_file)
    wb.close()
    
    print(f"[OK] Imported {len(df)} years of data for {sheet_name}")
    return True

def main():
    excel_file = Path('Equity_Analysis_Template.xlsx')
    clean_dir = Path('data/clean')
    
    if not excel_file.exists():
        print(f"[ERROR] Excel file not found: {excel_file}")
        return
    
    if not clean_dir.exists():
        print(f"[ERROR] Clean data directory not found: {clean_dir}")
        return
    
    imported = 0
    skipped = 0
    
    for csv_file in clean_dir.glob('*.csv'):
        # Skip sample files
        if 'sample' in csv_file.name.lower():
            continue
        
        sheet_name = COMPANY_MAPPING.get(csv_file.name)
        if not sheet_name:
            print(f"[WARN] No mapping found for {csv_file.name}. Skipping.")
            skipped += 1
            continue
        
        if import_company_data(excel_file, csv_file, sheet_name):
            imported += 1
        else:
            skipped += 1
    
    print(f"\n[SUMMARY] Imported {imported} companies, skipped {skipped} files")
    print(f"[OK] Excel file updated: {excel_file}")

if __name__ == "__main__":
    main()
