"""One-off look at the layout of CQC's files. Prints column names and totals only."""
import re, sys, time
from pathlib import Path
import pandas as pd
from python_calamine import CalamineWorkbook

LAS = ["Birmingham", "Coventry", "Dudley", "Sandwell", "Solihull", "Walsall", "Wolverhampton"]

def table(path, sheet):
    rows = CalamineWorkbook.from_path(path).get_sheet_by_name(sheet).to_python(skip_empty_area=True)
    h = next(i for i, r in enumerate(rows[:30]) if sum(bool(str(c).strip()) for c in r) >= 5)
    head = [str(c).strip() or f"_blank{i}" for i, c in enumerate(rows[h])]
    return h, pd.DataFrame(rows[h + 1:], columns=head)

def counts(df, col, n=40):
    print(f"\n  {col!r}: {df[col].nunique()} values, {int((df[col].astype(str).str.strip() == '').sum())} blank")
    for k, v in df[col].astype(str).value_counts().head(n).items():
        print(f"     {v:>7}  {k}")

for path in sys.argv[1:]:
    t = time.time(); wb = CalamineWorkbook.from_path(path)
    print(f"\n{'=' * 90}\n{Path(path).name}  sheets: {wb.sheet_names}")
    for sheet in wb.sheet_names:
        try:
            h, df = table(path, sheet)
        except StopIteration:
            print(f"\n-- {sheet}: no table (notes sheet)"); continue
        print(f"\n-- {sheet}: header on row {h + 1}, {len(df)} rows, {len(df.columns)} columns, {time.time() - t:.0f}s")
        for i, c in enumerate(df.columns):
            s = df[c]; kinds = s.map(lambda v: type(v).__name__).value_counts().to_dict()
            print(f"   {i:>3} {c}  | {kinds} | blank {int((s.astype(str).str.strip() == '').sum())}")
        la = next((c for c in df.columns if re.search("local authority", c, re.I)), None)
        idc = next((c for c in df.columns if re.fullmatch("location id", c, re.I)), None)
        if idc: print(f"   duplicate {idc}: {int(df[idc].duplicated().sum())}")
        if la:
            wm = df[df[la].astype(str).str.strip().isin(LAS)]
            print(f"   rows in the seven boroughs: {len(wm)}")
            for c in df.columns:
                if re.search(r"care home\?|rating|domain|service / population|inherited|publication type|location type|end reason|deactiv|primary inspection|status|^region$", c, re.I) \
                   and not re.search(r"manager|name|url|date", c, re.I) and df[c].nunique() < 60:
                    counts(wm, c)
            ch = next((c for c in df.columns if re.search(r"care home\?", c, re.I)), None)
            if ch:
                homes = wm[wm[ch].astype(str).str.upper().str.startswith("Y")]
                print("\n   care homes by borough:"); print(homes[la].value_counts().to_string())
                print("   unique homes:", homes[idc].nunique() if idc else "?")
