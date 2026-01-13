import argparse
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tickers", required=True, help="Comma-separated tickers (e.g., TCS.NS,INFY.NS)")
    p.add_argument("--start", default="2021-01-01")
    p.add_argument("--outdir", default="data/raw")
    args = p.parse_args()

    try:
        import yfinance as yf
    except ImportError:
        raise SystemExit("Install dependency: pip install yfinance")

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    for t in [x.strip() for x in args.tickers.split(",") if x.strip()]:
        df = yf.download(t, start=args.start, progress=False)
        if df.empty:
            print(f"[WARN] No data for {t}")
            continue
        df.reset_index(inplace=True)
        out = outdir / f"{t.replace('.','_')}_prices.csv"
        df.to_csv(out, index=False)
        print(f"[OK] Saved {out}")

if __name__ == "__main__":
    main()
