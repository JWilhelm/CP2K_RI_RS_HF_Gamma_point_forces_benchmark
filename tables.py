#!/usr/bin/env python3
"""tables.py: tables of the README from the outputs of this repository"""
import glob, gzip, os, re

print("Finite differences against analytic forces and stress\n")
print("| system | force components | largest force difference (Ha/bohr) | sum of all force differences (Ha/bohr) | sum of the nine stress differences (Ha) |")
print("|---|---|---|---|---|")
for folder in sorted(glob.glob("finite_differences/*")):
    text = gzip.open(folder + "/run.out.gz", "rt").read()
    summary = text.split("BEGIN OF SUMMARY")[-1]
    differences = [abs(float(line.split()[5])) for line in summary.splitlines()
                   if re.match(r"\s*DEBUG\|\s+\d+\s+[xyz]\s", line)]
    stress = re.search(r"Sum of differences\s+([-\d.]+)\s*\n", text.split("BEGIN OF SUMMARY")[0])
    stress = f"{float(stress.group(1)):.1e}" if stress and "Difference pv_virial" in text else "not calculated"
    print(f"| {os.path.basename(folder)} | {len(differences)} | {max(differences):.1e} | {sum(differences):.1e} | {stress} |")

if glob.glob("md_step_time/*"):
    print("\nWall time of the third geometry of an MD run and memory per node (24 MPI ranks times the largest peak memory of one rank)\n")
    print("| run | time (s) | memory (GiB) | potential energy of the three geometries (Ha) |")
    print("|---|---|---|---|")
    for folder in sorted(glob.glob("md_step_time/*")):
        rows = [line.split() for line in open(folder + "/run-1.ener") if not line.startswith("#")]
        peak = [int(line.split()[-1]) for line in gzip.open(folder + "/run.out.gz", "rt") if "MEMORY| Estimated peak process" in line][-1]
        print(f"| {os.path.basename(folder)} | {float(rows[2][6]):.1f} | {24*peak/1024:.0f} | {', '.join(row[4] for row in rows[:3])} |")

print("\nRuns on one node (128 cores), 16 MPI ranks with 8 threads\n")
print("| run | set-up before the first SCF step (s) | all exchange matrices (s) | whole run (s) | largest peak memory of one rank (GiB) | total energy (Ha) |\n|---|---|---|---|---|---|")
for folder in sorted(glob.glob("one_node_runs/*")):
    lines = gzip.open(folder + "/run.out.gz", "rt").read().splitlines()
    time = [[float(line.split()[-1]) for line in lines if re.match(rf" {routine} +\d+ +[\d.]+ ", line)][-1]
            for routine in ("setup_hfx_ri_rs_gamma", "exchange_matrix_gamma", "CP2K")]
    peak = int(open(folder + "/peak_memory_KiB.txt").read())/1024**2
    energy = [line.split()[-1] for line in lines if "ENERGY| Total FORCE_EVAL" in line][-1]
    print(f"| {os.path.basename(folder)} | {time[0]:.1f} | {time[1]:.1f} | {time[2]:.1f} | {peak:.2f} | {float(energy):.8f} |")
