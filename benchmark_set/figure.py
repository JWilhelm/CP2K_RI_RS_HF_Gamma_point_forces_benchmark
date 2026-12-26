# Wall time and memory of the 58 tests of the RI-RS benchmark set: current CP2K master against this pull request
import re, sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9})
def read(version, test):
    f = f"results/{version}/{test}"
    t = [l.split() for l in open(f + "/run.out") if re.match(r"\s*CP2K\s+1\s", l)]
    return float(t[-1][-1]), float(open(f + "/memory_MB").read())/1000
tests = [l.strip() for l in open("tests.txt") if l.strip()]
data, missing = {}, []
for t in tests:
    try: data[t] = read("master", t) + read("pr", t)
    except (OSError, IndexError, ValueError): missing.append(t)
groups = {"Hartree-Fock": ("HSE06", "PBE0", "wB97X"), "GW": ("GW", "evGW0", "COHSEX"), "RPA": ("RPA",)}
fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.3))
for ax, i, label, unit, ticks, name in ((axes[0], 0, "Wall time", "s", (10, 20, 50, 100, 200, 500, 1000), "(a)"),
                                        (axes[1], 1, "Memory", "GB", (1, 2, 5, 10, 20, 50, 100, 200, 500), "(b)")):
    x = [data[t][i] for t in data]; y = [data[t][i + 2] for t in data]
    lo, hi = min(x + y)/1.3, max(x + y)*1.3
    ax.plot([lo, hi], [lo, hi], color="0.5", lw=0.8, label="equal")
    for (g, p), c, m in zip(groups.items(), ("#0072B2", "#D55E00", "#009E73"), "os^"):
        s = [t for t in data if t.startswith(p)]
        ax.plot([data[t][i] for t in s], [data[t][i + 2] for t in s], m, color=c, ms=4, mfc="none", label=g)
    ax.set(xscale="log", yscale="log", xlim=(lo, hi), ylim=(lo, hi), aspect="equal",
           xlabel=f"{label} with the current CP2K master ({unit})", ylabel=f"{label} with this pull request ({unit})")
    for a in (ax.xaxis, ax.yaxis):
        v = [k for k in ticks if lo < k < hi]
        a.set_major_locator(FixedLocator(v)); a.set_major_formatter(FixedFormatter([str(k) for k in v])); a.set_minor_formatter(NullFormatter()); a.set_minor_locator(FixedLocator([]))
    ax.grid(True, color="0.85", lw=0.5); ax.set_axisbelow(True)
    ax.text(0.03, 0.97, name, transform=ax.transAxes, va="top", fontweight="bold")
    ax.legend(loc="lower right", frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=8)
fig.tight_layout(); fig.savefig(sys.argv[1], dpi=200)
for i, l in ((0, "time (s)"), (1, "memory (GB)")): print(l, *(round(sum(d[i + k] for d in data.values()), 1) for k in (0, 2)))
print(len(data), "tests, missing:", missing)
