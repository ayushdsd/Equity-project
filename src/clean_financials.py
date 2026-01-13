import argparse
import pandas as pd

COLMAP_EXAMPLE = {
    "year": "Year",
    "revenue": "Revenue",
    "cogs": "COGS",
    "opex": "Opex",
    "da": "D&A",
    "interest": "Interest",
    "tax": "Tax",
    "pat": "PAT",
    "shares_cr": "Shares_Cr",
    "price": "Price",
}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--in", dest="inp", required=True)
    p.add_argument("--out", dest="out", required=True)
    args = p.parse_args()

    df = pd.read_csv(args.inp)
    # Normalize column names
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # Rename to standard
    rename = {k:v for k,v in COLMAP_EXAMPLE.items() if k in df.columns}
    df = df.rename(columns=rename)

    # Create computed fields if missing
    if "EBIT" not in df.columns and {"Revenue","COGS","Opex","D&A"}.issubset(df.columns):
        df["EBIT"] = df["Revenue"] - df["COGS"] - df["Opex"] - df["D&A"]
    if "PBT" not in df.columns and {"EBIT","Interest"}.issubset(df.columns):
        df["PBT"] = df["EBIT"] - df["Interest"]

    # Order columns
    cols = ["Year","Revenue","COGS","Opex","D&A","Interest","EBIT","PBT","Tax","PAT","Shares_Cr","Price"]
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise SystemExit(f"Missing required columns after cleaning: {missing}")

    df = df[cols].sort_values("Year")
    df.to_csv(args.out, index=False)
    print(f"[OK] Wrote {args.out}")

if __name__ == "__main__":
    main()
