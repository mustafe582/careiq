import warnings, pandas as pd
from python_calamine import CalamineWorkbook
warnings.filterwarnings("ignore")
LAS = ["Birmingham", "Coventry", "Dudley", "Sandwell", "Solihull", "Walsall", "Wolverhampton"]; LA = "Location Local Authority"
def load(p, s):
    r = CalamineWorkbook.from_path(p).get_sheet_by_name(s).to_python(); return pd.DataFrame(r[1:], columns=[str(c).strip() for c in r[0]])
for p in ["raw/filters.ods", "raw/ratings.ods"]:
    for r in CalamineWorkbook.from_path(p).get_sheet_by_name("README").to_python():
        for c in r:
            t = str(c)
            if any(k in t.lower() for k in ("dormant", "dual reg", "primary id", "inherit", "regulatory history", "insufficient")): print("\n>>", t)
f = load("raw/filters.ods", "HSCA_Active_Locations"); d = load("raw/filters.ods", "Dual_Registration_Locations")
print("\nlast columns:", list(f.columns[-3:]))
allch = f[f["Care home?"] == "Y"]; h = allch[allch[LA].isin(LAS)]
u = allch[allch[LA].str.strip() == ""]; print("care homes with no LA, postcode areas:", u["Location Postal Code"].str.extract(r"^([A-Z]+)")[0].tolist(), "regions:", u["Location Region"].tolist())
dh = d[d["Location ID"].isin(h["Location ID"])]
print("dual rows", len(dh), "| primary==linked", int((dh["Primary ID"] == dh["Linked Organisation ID"]).sum()), "| primary in homes", int(dh["Primary ID"].isin(h["Location ID"]).sum()), "| distinct primaries", dh["Primary ID"].nunique(), "| primaries that are themselves listed as secondary", int(dh["Primary ID"].isin(dh["Location ID"]).sum()))
print("extra col for homes: flagged dual", int((h[f.columns[-2]].astype(str).str.strip() != "").sum()), "| distinct primary ids", h[f.columns[-1]].replace("", pd.NA).nunique()); print(h[f.columns[-2]].value_counts().to_string())
A = h.set_index("Location ID"); s = A.loc[dh["Location ID"]].reset_index(); p = A.loc[dh["Primary ID"]].reset_index()
for c in ["Care homes beds", "Location Postal Code", "Location Name", "Provider ID", "Brand ID", "Location Latest Overall Rating", "Dormant (Y/N)", "Service type - Care home service with nursing"]: print(f"  same {c}: {int((s[c].values == p[c].values).sum())} of {len(s)}")
print("  beds on secondary rows:", s["Care homes beds"].astype(float).sum(), " on their primaries:", p["Care homes beds"].astype(float).sum()); print(s[LA].value_counts().to_string())
print("secondary dormant and primary not / reverse:", int(((s["Dormant (Y/N)"] == "Y").values & (p["Dormant (Y/N)"] == "N").values).sum()), int(((s["Dormant (Y/N)"] == "N").values & (p["Dormant (Y/N)"] == "Y").values).sum()))
print("dormant homes beds", h[h["Dormant (Y/N)"] == "Y"]["Care homes beds"].astype(float).sum())
