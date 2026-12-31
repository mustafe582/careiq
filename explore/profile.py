"""One-off look at care homes in CQC's files. Prints totals only."""
import sys, warnings
import pandas as pd
from python_calamine import CalamineWorkbook
warnings.filterwarnings("ignore")
LAS = ["Birmingham", "Coventry", "Dudley", "Sandwell", "Solihull", "Walsall", "Wolverhampton"]
def load(p, s):
    r = CalamineWorkbook.from_path(p).get_sheet_by_name(s).to_python(); return pd.DataFrame(r[1:], columns=[str(c).strip() for c in r[0]])
def readme(p):
    print(f"\n### README {p}")
    for r in CalamineWorkbook.from_path(p).get_sheet_by_name("README").to_python():
        t = " | ".join(str(c) for c in r if str(c).strip())
        if t: print("  ", t[:400])
def vc(t, s): print(f"\n# {t}"); print(s.value_counts(dropna=False).head(40).to_string())
for p in ["raw/filters.ods", "raw/ratings.ods", "raw/deactivated.ods"]: readme(p)
f = load("raw/filters.ods", "HSCA_Active_Locations"); LA = "Location Local Authority"
allch = f[f["Care home?"] == "Y"]; h = allch[allch[LA].isin(LAS)].copy()
print("\nEngland care homes", len(allch), "| seven boroughs", len(h), "| care homes with no local authority", int((allch[LA].str.strip() == "").sum()))
vc("odd LA spellings containing borough names", f[f[LA].str.contains("|".join(LAS), na=False)][LA])
vc("Dormant", h["Dormant (Y/N)"]); print(pd.crosstab(h[LA], h["Dormant (Y/N)"]).to_string())
vc("Overall rating", h["Location Latest Overall Rating"]); print(pd.crosstab(h["Location Latest Overall Rating"], h["Dormant (Y/N)"]).to_string())
vc("Inherited", h["Inherited Rating (Y/N)"]); vc("Ownership", h["Provider Ownership Type"]); vc("Primary category", h["Location Primary Inspection Category"])
b = pd.to_numeric(h["Care homes beds"], errors="coerce"); print("\nbeds total", b.sum(), "missing", int(b.isna().sum()), "zero", int((b == 0).sum()), "min/median/max", b.min(), b.median(), b.max())
st = [c for c in f.columns if c.startswith("Service type")]; print("\nservice types used by homes"); print((h[st] == "Y").sum().loc[lambda s: s > 0].to_string())
n, r = "Service type - Care home service with nursing", "Service type - Care home service without nursing"
print(pd.crosstab(h[n], h[r]).to_string())
print("homes with >1 distinct service type (nursing and residential as one):", int((((h[st].drop(columns=[n, r]) == "Y").sum(axis=1)) > 0).sum()))
print("providers", h["Provider ID"].nunique(), "| blank postcode", int((h["Location Postal Code"].str.strip() == "").sum()), "| blank lat", int((h["Location Latitude"].astype(str).str.strip() == "").sum()), "| lat sample type", type(h["Location Latitude"].iloc[0]).__name__)
print("homes sharing a postcode", int(h["Location Postal Code"].duplicated(keep=False).sum()))
d = load("raw/filters.ods", "Dual_Registration_Locations"); vc("dual Relationship", d["Relationship"])
dh = d[d["Location ID"].isin(h["Location ID"])]; print("dual rows for our homes", len(dh), "| linked org also one of our homes", int(dh["Linked Organisation ID"].isin(h["Location ID"]).sum()), "| primary differs", int((dh["Primary ID"] != dh["Location ID"]).sum()))
q = load("raw/ratings.ods", "Locations"); q = q[q["Location ID"].isin(h["Location ID"])]
print("\nratings rows", len(q), "homes", q["Location ID"].nunique(), "of", len(h)); vc("Service group", q["Service / Population Group"]); vc("Report type", q["Report Type"])
o = q[(q["Service / Population Group"] == "Overall") & (q["Domain"] == "Overall")]; vc("ratings file overall", o["Latest Rating"])
print("duplicate (id, service, domain)", int(q.duplicated(["Location ID", "Service / Population Group", "Domain"]).sum()), "| with date", int(q.duplicated(["Location ID", "Service / Population Group", "Domain", "Publication Date"]).sum()))
m = h.merge(o[["Location ID", "Latest Rating", "Publication Date"]], on="Location ID", how="left", suffixes=("", "_r"))
print("\nfilters file against ratings file"); print(pd.crosstab(m["Location Latest Overall Rating"], m["Latest Rating"].fillna("(no row)")).to_string())
no = h[~h["Location ID"].isin(q["Location ID"])]; vc("homes missing from ratings file: overall in filters", no["Location Latest Overall Rating"]); vc("their start year", pd.to_datetime(no["Location HSCA start date"]).dt.year)
nr = h[~h["Location Latest Overall Rating"].isin(["Good", "Outstanding", "Requires improvement", "Inadequate"])]
s = q[q["Location ID"].isin(nr["Location ID"]) & (q["Service / Population Group"] != "Overall") & (q["Domain"] == "Overall")]
vc("no overall rating: service level ratings", s["Service / Population Group"] + " = " + s["Latest Rating"]); print("homes with a real service rating:", s[s["Latest Rating"].isin(["Good", "Outstanding", "Requires improvement", "Inadequate"])]["Location ID"].nunique())
import re; vc("URL shape", q["URL"].astype(str).map(lambda u: re.sub(r"\d", "9", u)[:80])); vc("Publication year", pd.to_datetime(o["Publication Date"], errors="coerce").dt.year)
x = load("raw/deactivated.ods", "Deactivated_Locations"); xc = x[(x["Care home?"] == "Y") & x[LA].isin(LAS)]; vc("deactivated status", xc["Location Status"]); vc("deactivated end year", pd.to_datetime(xc["Location HSCA End Date"], errors="coerce").dt.year)
key = lambda d: d["Location Postal Code"].str.replace(" ", ""); print("deactivated homes sharing a postcode with a current home", int(key(xc).isin(set(key(h))).sum()), "| ids in both files", int(x["Location ID"].isin(f["Location ID"]).sum()))
