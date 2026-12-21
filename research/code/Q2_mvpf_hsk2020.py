"""Q2 strand: MVPF analysis of the Hendren & Sprung-Keyser (2020, QJE) policy sample.

Input : welfare_website_data.csv  (from welfare_website_data.zip, Harvard Dataverse
        doi:10.7910/DVN/T5AKAW, datafile id 3630541; downloaded 2026-12-21)
Output: /home/user/Scratch/research/data/Q2_hsk2020_*.csv, Q2_hsk2020_*.png
Run   : python3 -I Q2_mvpf_hsk2020.py
No data are simulated; every number is computed from the authors' published file.
"""
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAW = "/home/user/Scratch/research/data/tmp_Q2/hsk/web/website_data.csv"
OUT = "/home/user/Scratch/research/data/"
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)

raw = pd.read_csv(RAW)
d = raw[raw.group_average == 0].copy()          # 108 individual policies
ga = raw[raw.group_average == 1].copy()         # 12 author-computed category averages

def tonum(s):
    """mvpf_l is a string column: '#NAME?' is an Excel-mangled '-Inf', 'Inf' is +inf."""
    s = s.astype(str).str.strip()
    out = pd.to_numeric(s.replace({"#NAME?": "-inf", "Inf": "inf", "nan": np.nan}), errors="coerce")
    return out
d["mvpf_l"] = tonum(d["mvpf_l"]); ga["mvpf_l"] = tonum(ga["mvpf_l"])

# ---- classifications -------------------------------------------------------
d["has_ci"] = d.mvpf_l.notna() & d.mvpf_u.notna()
d["inf"] = np.isinf(d.mvpf) & (d.mvpf > 0)                 # "pays for itself": WTP>0, net cost<0
d["ge5"] = d.mvpf >= 5                                     # includes infinite
d["lt1"] = d.mvpf < 1
d["net_cost_neg"] = d.c_on_pc < 0                          # net govt cost per $ programme cost < 0
d["ci_low_gt1"] = d.has_ci & (d.mvpf_l > 1)                # 95% CI lies above 1
d["ci_up_lt1"] = d.has_ci & (d.mvpf_u < 1)                 # 95% CI lies below 1
d["ci_low_ge5"] = d.has_ci & (d.mvpf_l >= 5)
d["ci_low_inf"] = d.has_ci & np.isinf(d.mvpf_l) & (d.mvpf_l > 0)
# "wide CI": the interval contains BOTH values below 1 and infinity (or -inf): uninformative
d["wide_ci"] = d.has_ci & (d.mvpf_l < 1) & (np.isinf(d.mvpf_u) | (d.mvpf_u >= 5))
d["child_cat"] = d.prog_type.isin(["Child Education", "Health Child", "College Child"])
d["age_bin"] = pd.cut(d.age_benef, [-0.1, 5, 17.99, 24.99, 44.99, 64.99, 120],
                      labels=["0-5", "6-17", "18-24", "25-44", "45-64", "65+"])
d["rct"] = (d.RCT_lottery_RD == "y")

def summ(g):
    n = len(g); nci = int(g.has_ci.sum())
    return pd.Series({
        "n": n,
        "median_mvpf": g.mvpf.median(),
        "p25": g.mvpf.quantile(.25, interpolation="lower"), "p75": g.mvpf.quantile(.75, interpolation="higher"),
        "share_ge5_or_inf": g.ge5.mean(), "share_inf": g.inf.mean(), "share_lt1": g.lt1.mean(),
        "share_netcost_neg": g.net_cost_neg.mean(),
        "median_netcost_per_$": g.c_on_pc.median(), "median_wtp_per_$": g.w_on_pc.median(),
        "n_with_ci": nci,
        "share_ci_above1": g.ci_low_gt1.sum() / nci if nci else np.nan,
        "share_ci_below1": g.ci_up_lt1.sum() / nci if nci else np.nan,
        "share_ci_lower_ge5": g.ci_low_ge5.sum() / nci if nci else np.nan,
        "share_wide_ci": g.wide_ci.sum() / nci if nci else np.nan,
        "median_age": g.age_benef.median(),
    })

print("N policies:", len(d), "| baseline sample:", int((d.baseline == 1).sum()),
      "| restricted:", int((d.restricted == 1).sum()), "| with CI:", int(d.has_ci.sum()))
print("\nOverall:\n", summ(d).round(3).to_string())

by_cat = d.groupby("prog_type").apply(summ, include_groups=False).sort_values("median_mvpf", ascending=False)
by_grp = d.groupby("group").apply(summ, include_groups=False)
by_age = d.groupby("age_bin", observed=True).apply(summ, include_groups=False)
print("\n== (a) by fine category (all 108) ==\n", by_cat.round(2).to_string())
print("\n== by broad group ==\n", by_grp.round(2).to_string())
print("\n== (a) by beneficiary age bin ==\n", by_age.round(2).to_string())
by_cat.to_csv(OUT + "Q2_hsk2020_by_category.csv"); by_age.to_csv(OUT + "Q2_hsk2020_by_age.csv")

# author-computed category averages (pooled WTP/pooled cost with bootstrap CI)
gcols = ["prog_type", "age_benef", "mvpf", "mvpf_l", "mvpf_u", "c_on_pc", "w_on_pc", "mvpf_pbc", "mvpf_rob_d7", "mvpf_rob_d10"]
print("\n== authors' own category averages (group_average==1 rows) ==\n", ga[gcols].round(2).to_string(index=False))
ga[gcols].to_csv(OUT + "Q2_hsk2020_author_group_averages.csv", index=False)

# ---- (b) robustness of the ranking ----------------------------------------
def cat_table(sub, col="mvpf"):
    g = sub.groupby("prog_type")[col]
    return pd.DataFrame({"n": g.size(), "median": g.median(),
                         "share_ge5": g.apply(lambda x: (x >= 5).mean()),
                         "share_lt1": g.apply(lambda x: (x < 1).mean())})

specs = {
    "all108": (d, "mvpf"),
    "baseline95": (d[d.baseline == 1], "mvpf"),
    "restricted59": (d[d.restricted == 1], "mvpf"),
    "drop_wide_ci": (d[d.has_ci & ~d.wide_ci], "mvpf"),
    "ci_only": (d[d.has_ci], "mvpf"),
    "pubbias_corrected": (d, "mvpf_pbc"),
    "disc7": (d, "mvpf_rob_d7"), "disc10": (d, "mvpf_rob_d10"), "disc1": (d, "mvpf_rob_d1"),
    "tax10": (d, "mvpf_rob_t10"), "tax30": (d, "mvpf_rob_t30"),
    "rct_only": (d[d.rct], "mvpf"),
    "post1990": (d[d.year_implementation >= 1990], "mvpf"),
}
rows = []
for name, (sub, col) in specs.items():
    t = cat_table(sub.dropna(subset=[col]), col)
    for pt, r in t.iterrows():
        rows.append({"spec": name, "prog_type": pt, **r.to_dict()})
rob = pd.DataFrame(rows)
rob.to_csv(OUT + "Q2_hsk2020_robustness_by_category.csv", index=False)
med = rob.pivot(index="prog_type", columns="spec", values="median")[list(specs)]
nn = rob.pivot(index="prog_type", columns="spec", values="n")[list(specs)]
print("\n== (b) median MVPF by category under alternative samples/assumptions ==\n", med.round(2).to_string())
print("\n   n per cell:\n", nn.fillna(0).astype(int).to_string())

# children-vs-adults contrast under each spec
rows = []
for name, (sub, col) in specs.items():
    s = sub.dropna(subset=[col])
    for lab, m in [("child-targeted (Child Educ, Health Child, College Child)", s.child_cat), ("adult-targeted (all other)", ~s.child_cat)]:
        x = s.loc[m, col]
        rows.append({"spec": name, "group": lab, "n": len(x), "median": x.median(),
                     "share_ge5_or_inf": (x >= 5).mean(), "share_inf": (np.isinf(x) & (x > 0)).mean(), "share_lt1": (x < 1).mean()})
ca = pd.DataFrame(rows); ca.to_csv(OUT + "Q2_hsk2020_child_vs_adult.csv", index=False)
print("\n== child-targeted vs adult-targeted categories ==\n", ca.round(3).to_string(index=False))

# wide-CI anatomy
w = d[d.has_ci].groupby("prog_type").agg(n_ci=("wide_ci", "size"), n_wide=("wide_ci", "sum"),
                                         n_ci_above1=("ci_low_gt1", "sum"), n_ci_below1=("ci_up_lt1", "sum"),
                                         n_ci_lower_inf=("ci_low_inf", "sum"))
print("\n== CI anatomy by category (policies with CI) ==\n", w.to_string())
print("\nPolicies whose 95% CI lower bound is itself infinite (robust 'pays for itself'):",
      sorted(d.loc[d.ci_low_inf, "program"]))
print("Policies with CI lower bound >= 5:", sorted(d.loc[d.ci_low_ge5, "program"]))
print("Point-estimate MVPF>=5/inf but CI includes values < 1:",
      int((d.ge5 & d.has_ci & (d.mvpf_l < 1)).sum()), "of", int((d.ge5 & d.has_ci).sum()))

# ---- age gradient: rank statistics & regressions ---------------------------
from scipy import stats
import statsmodels.api as sm
fin = d.copy()
fin["rank_mvpf"] = fin.mvpf.rank(method="average")          # inf ties at top; negative at bottom
rho, p = stats.spearmanr(fin.age_benef, fin.rank_mvpf)
print(f"\nSpearman rho(age, MVPF rank), all 108: {rho:.3f} (p={p:.2g})")
for nm, s in [("baseline95", fin[fin.baseline == 1]), ("restricted59", fin[fin.restricted == 1]),
              ("drop_wide_ci", fin[fin.has_ci & ~fin.wide_ci]), ("excl College Adult", fin[fin.prog_type != "College Adult"])]:
    r_, p_ = stats.spearmanr(s.age_benef, s.mvpf.rank())
    print(f"  {nm}: rho={r_:.3f} p={p_:.2g} n={len(s)}")
# Linear probability model, HC1 SEs, clustering impossible (policy-level) -> descriptive only
X = sm.add_constant(pd.DataFrame({"age_decades": fin.age_benef / 10.0}))
for y in ["ge5", "lt1", "net_cost_neg"]:
    m = sm.OLS(fin[y].astype(float), X).fit(cov_type="HC1")
    print(f"LPM {y} ~ age/10: b={m.params['age_decades']:.3f} (se {m.bse['age_decades']:.3f}), const={m.params['const']:.3f}, n={int(m.nobs)}")
X2 = sm.add_constant(pd.DataFrame({"age_decades": fin.age_benef / 10.0, "rct": fin.rct.astype(float),
                                   "year": (fin.year_implementation - 1990) / 10.0,
                                   "log_inc": np.log(fin.inc_benef)})).dropna()
m2 = sm.OLS(fin.loc[X2.index, "ge5"].astype(float), X2).fit(cov_type="HC1")
print("LPM ge5 ~ age + rct + year + log income:\n", m2.summary2().tables[1].round(3).to_string())
# identification-quality check
print("\nMVPF by research design (RCT/lottery/RD = y):\n",
      d.groupby("rct").apply(summ, include_groups=False)[["n", "median_mvpf", "share_ge5_or_inf", "share_lt1", "share_wide_ci"]].round(3).to_string())
print("\nWithin child-targeted categories, by design:\n",
      d[d.child_cat].groupby(["prog_type", "rct"]).apply(summ, include_groups=False)[["n", "median_mvpf", "share_ge5_or_inf", "share_lt1"]].round(3).to_string())

# ---- mechanism: how much of 'pays for itself' comes from fiscal externality on earnings
d["fiscal_offset_per_$"] = 1 - d.c_on_pc     # share of programme outlay recouped (>1 => net cost negative)
print("\nFiscal offset (1 - net cost/programme cost), median by category:\n",
      d.groupby("prog_type")["fiscal_offset_per_$"].median().sort_values(ascending=False).round(2).to_string())

# ---- publication-bias corrected comparison --------------------------------
pb = d.dropna(subset=["mvpf_pbc"])
chg = pd.DataFrame({"n": pb.groupby("prog_type").size(),
                    "inf_base": pb.groupby("prog_type").apply(lambda g: (np.isinf(g.mvpf) & (g.mvpf > 0)).sum(), include_groups=False),
                    "inf_pbc": pb.groupby("prog_type").apply(lambda g: (np.isinf(g.mvpf_pbc) & (g.mvpf_pbc > 0)).sum(), include_groups=False),
                    "ge5_base": pb.groupby("prog_type").apply(lambda g: (g.mvpf >= 5).sum(), include_groups=False),
                    "ge5_pbc": pb.groupby("prog_type").apply(lambda g: (g.mvpf_pbc >= 5).sum(), include_groups=False)})
print("\n== publication-bias-corrected point estimates: counts of infinite / >=5 ==\n", chg.to_string())
print("Totals:", chg.sum().to_dict())

# ---- save clean policy-level file ------------------------------------------
keep = ["program", "small_label_name", "group", "prog_type", "baseline", "restricted", "RCT_lottery_RD", "age_benef", "age_bin",
        "inc_benef", "year_implementation", "mvpf", "mvpf_l", "mvpf_u", "c_on_pc", "c_on_pc_l", "c_on_pc_u", "w_on_pc",
        "mvpf_pbc", "mvpf_rob_d1", "mvpf_rob_d7", "mvpf_rob_d10", "mvpf_rob_t10", "mvpf_rob_t30",
        "has_ci", "wide_ci", "ci_low_gt1", "ci_up_lt1", "ci_low_ge5", "ci_low_inf", "child_cat"]
d[keep].to_csv(OUT + "Q2_hsk2020_policies.csv", index=False)

# ---- charts ----------------------------------------------------------------
CAP = 6.0
def capv(x):  # plot infinity just above the cap; clip negatives at -1
    return np.where(np.isinf(x) & (x > 0), CAP + 0.6, np.clip(x, -1, CAP))
groups = [("Child Education", "#1b6ca8"), ("Health Child", "#2a9d8f"), ("College Child", "#8ab17d"),
          ("College Adult", "#b9b9b9"), ("Job Training", "#e9c46a"), ("Unemp. Ins.", "#f4a261"),
          ("Cash Transfers", "#e76f51"), ("Top Taxes", "#6d597a")]
other = "#d9d9d9"
fig, ax = plt.subplots(figsize=(10, 6))
cmap = dict(groups)
for pt, g in d.groupby("prog_type"):
    ax.scatter(g.age_benef, capv(g.mvpf), s=np.where(g.wide_ci, 22, 55), c=cmap.get(pt, other),
               edgecolor="k", linewidth=0.4, alpha=np.where(g.wide_ci, 0.45, 0.95).tolist(),
               label=pt if pt in cmap else None, zorder=3)
ax.scatter([], [], c=other, edgecolor="k", linewidth=0.4, label="Other categories")
ax.axhline(1, color="k", lw=0.8, ls="--"); ax.axhline(CAP + 0.3, color="grey", lw=0.5)
ax.set_yticks([-1, 0, 1, 2, 3, 4, 5, 6, CAP + 0.6]); ax.set_yticklabels(["<=-1", "0", "1", "2", "3", "4", "5", ">=6", "inf"])
ax.set_xlabel("Average age of beneficiaries (years)"); ax.set_ylabel("MVPF (WTP per $ of net government cost)")
ax.set_title("H&SK (2020) sample: MVPF vs beneficiary age, 108 US policies\n(small faint markers: 95% CI spans both <1 and >=5/inf)")
ax.legend(fontsize=8, ncol=3, frameon=False, loc="upper right", bbox_to_anchor=(1, 0.86)); ax.grid(alpha=0.2)
fig.tight_layout(); fig.savefig(OUT + "Q2_hsk2020_mvpf_vs_age.png", dpi=150); plt.close(fig)

order = by_cat.index.tolist()
fig, ax = plt.subplots(figsize=(10, 5.5))
y = np.arange(len(order))
a = by_cat.loc[order, "share_ge5_or_inf"].values; b = by_cat.loc[order, "share_lt1"].values; mid = 1 - a - b
ax.barh(y, a, color="#1b6ca8", label="MVPF >= 5 or infinite")
ax.barh(y, mid, left=a, color="#cfd8dc", label="1 <= MVPF < 5")
ax.barh(y, b, left=a + mid, color="#e76f51", label="MVPF < 1")
ax.set_yticks(y); ax.set_yticklabels([f"{o} (n={int(by_cat.loc[o, 'n'])})" for o in order]); ax.invert_yaxis()
ax.set_xlabel("Share of policies in category"); ax.set_title("H&SK (2020): distribution of point-estimate MVPFs by category")
ax.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.22)); fig.tight_layout()
fig.savefig(OUT + "Q2_hsk2020_category_shares.png", dpi=150); plt.close(fig)
print("\nwrote outputs to", OUT)

# ---- pooled category MVPFs (authors' method: mean WTP / mean net cost per $ of programme cost) and
#      leave-one-out sensitivity ---------------------------------------------------------------------
def pooled(w, c):
    W, C = np.nanmean(w), np.nanmean(c)
    if C <= 0 and W > 0: return np.inf
    return W / C
rows = []
base = d[d.baseline == 1]
for pt, g in base.groupby("prog_type"):
    r = {"prog_type": pt, "n": len(g), "mean_wtp": g.w_on_pc.mean(), "mean_netcost": g.c_on_pc.mean(),
         "pooled_mvpf": pooled(g.w_on_pc, g.c_on_pc)}
    loo = [pooled(g.w_on_pc.drop(i), g.c_on_pc.drop(i)) for i in g.index] if len(g) > 1 else [np.nan]
    r["loo_min"], r["loo_max"] = np.nanmin(loo), np.nanmax(loo)
    r["loo_min_dropped"] = g.program.iloc[int(np.nanargmin(loo))] if len(g) > 1 else ""
    nw = g[g.has_ci & ~g.wide_ci]
    r["n_not_wide"] = len(nw); r["pooled_drop_wide_ci"] = pooled(nw.w_on_pc, nw.c_on_pc) if len(nw) else np.nan
    for tag in ["rob_d5", "rob_d7", "rob_d10"]:
        r["pooled_" + tag] = pooled(g["w_on_pc_" + tag], g["c_on_pc_" + tag])
        r["mean_netcost_" + tag] = g["c_on_pc_" + tag].mean()
    rc = g[g.rct]
    r["n_rct"] = len(rc); r["pooled_rct_only"] = pooled(rc.w_on_pc, rc.c_on_pc) if len(rc) else np.nan
    rows.append(r)
pl = pd.DataFrame(rows).set_index("prog_type").sort_values("mean_netcost")
pl.to_csv(OUT + "Q2_hsk2020_pooled_category_mvpf.csv")
print("\n== pooled category MVPF (baseline sample), leave-one-out, drop-wide-CI, discount-rate variants ==\n", pl.round(2).to_string())
