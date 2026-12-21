"""Q2 strand: MVPFs of climate policies (Hahn, Hendren, Metcalfe, Sprung-Keyser 2024/25).

Input : github.com/Policy-Impacts/mvpf-climate (cloned 2026-12-21, depth 1)
          data/policy_details_v3.xlsx  (policy metadata)
          data/4_results/<run>/compiled_results_all_uncorrected_vJK.dta (authors' saved point estimates)
Output: /home/user/Scratch/research/data/Q2_climate_*.csv, Q2_climate_*.png
Run   : python3 -I Q2_mvpf_climate2024.py
Note  : the saved .dta files hold point estimates only (replications==0, CI columns empty);
        bootstrap CIs are therefore NOT analysed here.
"""
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

B = "/home/user/Scratch/research/data/tmp_Q2/mvpf-climate/data/"
OUT = "/home/user/Scratch/research/data/"
pd.set_option("display.width", 230); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)

RUNS = {  # label -> results folder (authors' run names)
    "scc193": "2025-08-24_23-02-10__full_current_193",       # baseline: 2020 context, SCC $193
    "scc76": "2025-08-24_02-44-00__full_current_76",
    "scc337": "2025-08-24_03-08-54__full_current_337",
    "scc1367": "2025-08-24_03-33-27__full_current_1367",
    "no_lbd": "2025-08-24_04-34-44__full_current_no_lbd",    # no learning-by-doing spillovers
    "incontext": "2025-08-24_04-22-27__full_incontext",      # evaluated in original year/context
    "noprofits": "2025-08-24_04-57-33__full_current_noprofits",
}
def load(run):
    d = pd.read_stata(B + "4_results/" + run + "/compiled_results_all_uncorrected_vJK.dta")
    return d.pivot_table(index="program", columns="component_type", values="component_value", aggfunc="first")

meta = pd.read_excel(B + "policy_details_v3.xlsx", sheet_name="Sheet1")
meta = meta[["program", "program_label_short", "year_in_context", "broad_category", "group_label",
             "extended", "international", "regulation", "no_SE"]]
res = {k: load(v) for k, v in RUNS.items()}
m = meta.copy()
for k, r in res.items():
    m["mvpf_" + k] = m.program.map(r["MVPF"])
b = res["scc193"]
for c in ["WTP", "cost", "program_cost", "WTP_USPres", "WTP_USFut", "WTP_RoW", "wtp_soc", "wtp_private", "cost_curve", "WTP_cc"]:
    if c in b.columns: m[c] = m.program.map(b[c])
# The authors encode an infinite MVPF as 99999
for c in [c for c in m.columns if c.startswith("mvpf_")]:
    m[c] = m[c].mask(m[c] >= 99998, np.inf)
# MVPF counting only willingness to pay accruing to US residents (present + future generations).
# The three-way split WTP_USPres + WTP_USFut + WTP_RoW equals WTP exactly for most policies, but for
# wind, solar, EV and hybrid policies (dynamic learning-by-doing models) it sums to a different total
# (the 'WTP_cc' component), so there we rescale proportionally and flag the result as approximate.
m["split_sum"] = m.WTP_USPres + m.WTP_USFut + m.WTP_RoW
m["split_exact"] = (m.split_sum / m.WTP - 1).abs() < 0.01
us_share = (m.WTP_USPres + m.WTP_USFut) / m.split_sum
m["mvpf_us_only"] = np.where(m.split_exact, (m.WTP_USPres + m.WTP_USFut) / m.cost, m.WTP * us_share / m.cost)
m.loc[m.mvpf_scc193.isna(), "mvpf_us_only"] = np.nan
m["mvpf_us_present_only"] = np.where(m.split_exact, m.WTP_USPres / m.cost, m.WTP * (m.WTP_USPres / m.split_sum) / m.cost)
m.loc[m.mvpf_scc193.isna(), "mvpf_us_present_only"] = np.nan
m["row_share_of_wtp"] = m.WTP_RoW / m.split_sum
m["cost_curve_share_of_wtp"] = m.cost_curve / m.WTP
m["baseline_sample"] = m.extended.isna() & m.international.isna() & m.regulation.isna()
m.to_csv(OUT + "Q2_climate_policies.csv", index=False)

print("policies:", len(m), "| with MVPF at SCC193:", int(m.mvpf_scc193.notna().sum()),
      "| baseline US sample (not extended/international/regulation):", int(m.baseline_sample.sum()))
print(m.broad_category.value_counts().to_string())

def summ(g, col="mvpf_scc193"):
    x = g[col].dropna()
    return pd.Series({"n": len(x), "median": x.median(), "min": x.min(), "max": x.max(),
                      "share_ge5": (x >= 5).mean(), "share_gt1": (x > 1).mean(), "share_lt1": (x < 1).mean()})

print("\n== (c) by broad category, SCC $193, all policies with an MVPF ==")
print(m.groupby("broad_category").apply(summ, include_groups=False).round(2).to_string())
bs = m[m.baseline_sample]
print("\n== baseline US sample only ==")
print(bs.groupby("broad_category").apply(summ, include_groups=False).round(2).to_string())
bg = bs.groupby(["broad_category", "group_label"]).apply(summ, include_groups=False)
print("\n== baseline US sample by policy group ==\n", bg.round(2).to_string())
bg.to_csv(OUT + "Q2_climate_by_group.csv")

# sensitivity of group medians to SCC, learning-by-doing, US-only benefits
cols = ["mvpf_scc76", "mvpf_scc193", "mvpf_scc337", "mvpf_no_lbd", "mvpf_incontext", "mvpf_noprofits", "mvpf_us_only", "mvpf_us_present_only"]
sens = bs.groupby(["broad_category", "group_label"])[cols].median()
sens["n"] = bs.groupby(["broad_category", "group_label"]).size()
sens["median_RoW_share_of_WTP"] = bs.groupby(["broad_category", "group_label"]).row_share_of_wtp.median()
sens["us_only_is_exact"] = bs.groupby(["broad_category", "group_label"]).split_exact.all()
print("\n== median MVPF by group under alternative assumptions (baseline US sample) ==\n", sens.round(2).to_string())
sens.to_csv(OUT + "Q2_climate_sensitivity_by_group.csv")

bc = bs.groupby("broad_category")[cols].median(); bc["n"] = bs.groupby("broad_category").size()
print("\n== by broad category ==\n", bc.round(2).to_string())
for c in cols:
    x = bs[bs.broad_category == "Subsidies"][c]
    print(f"Subsidies {c}: n={x.notna().sum()} share>1={(x > 1).mean():.2f} share>=2={(x >= 2).mean():.2f} share>=5={(x >= 5).mean():.2f}")

# Revenue raisers: MVPF is the welfare cost per $ of revenue raised (lower = cheaper to raise revenue)
rr = m[m.broad_category == "Revenue Raisers"]
print("\nRevenue raisers (MVPF of the tax *cut*; <1 means raising $1 costs society <$1):")
print(rr.groupby("group_label")[["mvpf_scc76", "mvpf_scc193", "mvpf_scc337", "mvpf_us_only"]].median().round(2).to_string())
print("gas taxes n:", int((rr.group_label == "Gasoline Taxes").sum()), "range at SCC193:",
      rr[rr.group_label == "Gasoline Taxes"].mvpf_scc193.min().round(2), rr[rr.group_label == "Gasoline Taxes"].mvpf_scc193.max().round(2))

# Nudges detail & international detail
show = ["program_label_short", "group_label", "mvpf_scc76", "mvpf_scc193", "mvpf_scc337", "mvpf_no_lbd", "mvpf_us_only"]
print("\nNudges:\n", m[m.broad_category == "Marketing and Nudges"][show].round(2).to_string(index=False))
print("\nInternational:\n", m[m.broad_category == "International"][show].round(2).to_string(index=False))

# ---- chart: group medians at three SCC values + no learning-by-doing ---------
g = sens.reset_index()
g = g[g.broad_category.isin(["Subsidies", "Marketing and Nudges", "Revenue Raisers"])].sort_values(["broad_category", "mvpf_scc193"], ascending=[False, False])
lab = [f"{r.group_label} (n={int(r.n)})" for r in g.itertuples()]
y = np.arange(len(g))
fig, ax = plt.subplots(figsize=(10, 6.5))
ax.hlines(y, g.mvpf_scc76, g.mvpf_scc337, color="#9aa5ab", lw=2, zorder=1, label=r"range: SCC \$76 to \$337")
ax.scatter(g.mvpf_scc193, y, s=130, color="#1b6ca8", zorder=3, label=r"SCC \$193 (baseline)")
ax.scatter(g.mvpf_no_lbd, y, s=45, marker="D", facecolor="white", edgecolor="#e76f51", linewidth=1.5, zorder=4, label=r"SCC \$193, no learning-by-doing")
ax.scatter(g.mvpf_us_only, y, s=45, marker="s", facecolor="white", edgecolor="#2a9d8f", linewidth=1.5, zorder=4, label=r"SCC \$193, US-resident benefits only (approx. for wind/solar/EV/hybrid)")
ax.axvline(1, color="k", ls="--", lw=0.8)
ax.set_yticks(y); ax.set_yticklabels(lab); ax.invert_yaxis()
ax.set_xlabel("Median MVPF across policies in group (point estimates)")
ax.set_title("Climate policies (Hahn et al.): median MVPF by policy group, baseline US sample")
ax.legend(frameon=False, fontsize=8, loc="lower right"); ax.grid(axis="x", alpha=0.2)
fig.tight_layout(); fig.savefig(OUT + "Q2_climate_group_medians.png", dpi=150); plt.close(fig)
print("\nwrote outputs to", OUT)
