#!/usr/bin/env python3
"""tables.py: tables of the README from the outputs of this repository"""
import glob, gzip, os, re

print("Finite differences against analytic forces and stress\n")
print("| system | force components | largest force difference (Ha/bohr) | sum of all force differences (Ha/bohr) | sum of the nine stress differences (Ha) |")
print("|---|---|---|---|---|")
for folder in sorted(glob.glob("finite_differences/*")):
    text = gzip.open(folder + "/run.out.gz", "rt").read()
    summary = text.split("BEGIN OF SUMMARY")[1]
    differences = [abs(float(line.split()[5])) for line in summary.splitlines()
                   if re.match(r"\s*DEBUG\|\s+\d+\s+[xyz]\s", line)]
    stress = re.search(r"Sum of differences\s+([-\d.]+)\s*\n", text.split("BEGIN OF SUMMARY")[0])
    stress = f"{float(stress.group(1)):.1e}" if stress and "Difference pv_virial" in text else "molecule, no cell"
    print(f"| {os.path.basename(folder)} | {len(differences)} | {max(differences):.1e} | {sum(differences):.1e} | {stress} |")

if glob.glob("md_step_time/*"):
    print("\nWall time of the third geometry of an MD run (s)\n")
    print("| run | time (s) | potential energy of the three geometries (Ha) |")
    print("|---|---|---|")
    for folder in sorted(glob.glob("md_step_time/*")):
        rows = [line.split() for line in open(folder + "/run-1.ener") if not line.startswith("#")]
        print(f"| {os.path.basename(folder)} | {float(rows[2][6]):.1f} | {', '.join(row[4] for row in rows[:3])} |")
