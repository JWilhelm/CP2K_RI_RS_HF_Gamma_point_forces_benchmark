# RI-RS Hartree-Fock exchange at the Γ point: forces, stress and MD

Inputs and outputs for the CP2K pull request "RI-RS Hartree-Fock exchange at the Γ point: forces, stress and MD". It implements the forces and the stress tensor of `DFT%XC%HF%RI_RS` for runs without k-points.

- `finite_differences/`: `RUN_TYPE DEBUG`. CP2K computes the forces and the stress tensor analytically and from energies of displaced atoms and strained cells. `fd_32_water_*`: force on one O atom in 32 H₂O with PBE0 (RI-RS or four-centre integrals in the ADMM basis) and with PBE. Two of these runs stop at the end because CP2K demands a smaller difference than the plane-wave grid allows; with a cutoff of 1200 Ry instead of 500 Ry the largest difference falls from 1.5E-5 to 4E-6 Ha/bohr.
- `nve_32_water/`: MD of 32 H₂O with PBE0 at constant energy, 200 steps of 0.5 fs, with RI-RS in the ADMM basis and with the standard four-centre integrals in the ADMM basis (HFX with ADMM).
- `md_step_time/`: three geometries of an MD run on one node (AMD Turin, 192 cores, 24 MPI ranks with 8 threads), with RI-RS in the ADMM basis and with HFX and ADMM.
- `one_node_runs/`: current CP2K master and pull request on one node (AMD Milan, 128 cores): 216 Si with HSE06 (15 SCF steps, not converged), a whole SCF run of 32 H₂O with PBE0 and ADMM, and the set-up before the first SCF step for 64 Si and 32 H₂O (PBE0 with ADMM, one SCF step). `peak_memory_KiB.txt` is the largest peak memory of an MPI rank measured by Slurm (MaxRSS); the peak that CP2K prints misses short peaks.
- `benchmark_set/`: all 58 tests of the RI-RS benchmark set (https://github.com/JWilhelm/CP2K_RI_RS_benchmark_set) with the current CP2K master and with the pull request; tables in `benchmark_set/RESULTS.md`, figure `benchmark_set/benchmark_set.png`. The sums of the times (6220 and 6207 s) and of the memory (4748 and 4741 GB) are nearly unchanged. Some results change slightly. The changed order of the three-centre integral contractions introduces rounding differences that can be amplified by the grid optimisation. With the same grid and AUTO_RI basis, all 21 Hartree-Fock tests that were compared agree within 1E-12 Ha (`benchmark_set/same_grid`); GW and RPA cannot be compared in this way. Differences of comparable magnitude also occur with the current CP2K master alone when the number of MPI ranks and threads changes. The largest change of a band gap, 0.05 eV for COHSEX of hBN, is in an unphysical empty state far below the valence band; there the other division of ranks and threads changes it by 0.01 eV.
- `tables.py`: writes the tables below from the outputs.

Builds: `one_node_runs` uses the CP2K master of 26 December 2026 and the last commit of the pull request, `benchmark_set` the CP2K master of 25 December 2026 (684e5c5) without and with an earlier state of the pull request. The runs with the pull request in the other folders were made with earlier states of it as well. All 424 RI-RS regtests are correct with the pull request. User names, node names and paths in the outputs are replaced by placeholders. The basis sets and potentials are in the `data` folder of CP2K.

## Test systems of the finite differences

| folder | system | interaction |
|---|---|---|
| fd_mol_mix | H₂O molecule | `MIX_CL` |
| fd_slab_sr | H₂O, periodic in x and y | `SHORTRANGE` |
| fd_crystal_sr | H₂O in a triclinic crystal | `SHORTRANGE` |
| fd_crystal_mix | H₂O in a triclinic crystal | `MIX_CL` |
| fd_water2_all | 2 H₂O in a periodic cell | `SHORTRANGE` |
| fd_water3_all | 3 H₂O in a periodic cell, fit on all grid points | `SHORTRANGE` |
| fd_he8_all | 8 He atoms in a triclinic crystal, fit on all grid points | `SHORTRANGE` |
| fd_he2_direct_sum | 2 He atoms in a cubic crystal, AUTO_RI, ω = 1.0 bohr⁻¹ (direct lattice sum) | `SHORTRANGE` |
| fd_dimer_mix | 2 H₂O molecules | `MIX_CL` |
| fd_he2_ewald_sum | the same with ω = 0.33 bohr⁻¹ (Ewald sum) | `SHORTRANGE` |
| fd_slab_sr_cutoff_800 | the slab with a cutoff of 800 Ry | `SHORTRANGE` |
| fd_slab_pbe_no_hf | the slab with PBE, without Hartree-Fock exchange (current CP2K master) | none |

The stress of the slab differs by 8.9E-6 Ha from the finite differences, more than in the crystals. PBE without Hartree-Fock exchange gives the same difference (9.4E-6 Ha) for this slab, so it does not come from the exchange.

<!-- tables -->
## Results

Finite differences against analytic forces and stress

| system | force components | largest force difference (Ha/bohr) | sum of all force differences (Ha/bohr) | sum of the nine stress differences (Ha) |
|---|---|---|---|---|
| fd_32_water_pbe | 3 | 1.8e-05 | 4.4e-05 | not calculated |
| fd_32_water_pbe0_four_centre | 3 | 1.6e-05 | 4.0e-05 | not calculated |
| fd_32_water_pbe0_ri_rs | 3 | 1.5e-05 | 3.5e-05 | not calculated |
| fd_32_water_pbe0_ri_rs_cutoff_1200 | 3 | 4.4e-06 | 6.9e-06 | not calculated |
| fd_crystal_mix | 9 | 7.0e-07 | 2.1e-06 | 9.2e-08 |
| fd_crystal_sr | 9 | 7.2e-07 | 2.3e-06 | 7.2e-08 |
| fd_dimer_mix | 6 | 4.9e-07 | 1.3e-06 | not calculated |
| fd_he2_direct_sum | 6 | 0.0e+00 | 0.0e+00 | 3.2e-07 |
| fd_he2_ewald_sum | 6 | 0.0e+00 | 0.0e+00 | 5.7e-07 |
| fd_he8_all | 6 | 3.0e-08 | 7.0e-08 | 2.2e-08 |
| fd_mol_mix | 9 | 6.8e-07 | 2.0e-06 | not calculated |
| fd_slab_pbe_no_hf | 9 | 3.4e-06 | 8.4e-06 | 9.4e-06 |
| fd_slab_sr | 9 | 7.2e-07 | 2.4e-06 | 8.9e-06 |
| fd_slab_sr_cutoff_800 | 9 | 7.2e-07 | 2.2e-06 | 8.9e-06 |
| fd_water2_all | 6 | 4.3e-07 | 1.4e-06 | 8.8e-08 |
| fd_water3_all | 6 | 7.2e-07 | 1.7e-06 | 1.7e-07 |

Wall time of the third geometry of an MD run and memory per node (24 MPI ranks times the largest peak memory of one rank)

| run | time (s) | memory (GiB) | potential energy of the three geometries (Ha) |
|---|---|---|---|
| 64_H2O_HSE06_four_centre_integrals_admm | 27.3 | 40 | -1102.887348309, -1102.878033838, -1102.858894060 |
| 64_H2O_HSE06_ri_rs_in_admm_basis | 36.0 | 50 | -1102.869125139, -1102.859827847, -1102.840732263 |
| 64_H2O_PBE0_four_centre_integrals_admm | 15.5 | 40 | -1102.960704168, -1102.951361294, -1102.932177891 |
| 64_H2O_PBE0_ri_rs_in_admm_basis | 33.7 | 49 | -1102.939810352, -1102.930500008, -1102.911397507 |
| 64_Si_HSE06_four_centre_integrals_admm | 129.5 | 60 | -252.274520202, -252.274608445, -252.274582891 |
| 64_Si_HSE06_ri_rs_in_admm_basis | 18.7 | 28 | -252.273812081, -252.273900273, -252.273874494 |
| 64_Si_PBE0_four_centre_integrals_admm | 39.5 | 62 | -252.349906247, -252.349996789, -252.349972897 |
| 64_Si_PBE0_ri_rs_in_admm_basis | 17.8 | 28 | -252.349483580, -252.349574246, -252.349551048 |

Runs on one node (128 cores), 16 MPI ranks with 8 threads

| run | set-up before the first SCF step (s) | all exchange matrices (s) | whole run (s) | largest peak memory of one rank (GiB) | total energy (Ha) |
|---|---|---|---|---|---|
| 216_Si_HSE06_15_SCF_steps_cp2k_master | 103.6 | 122.4 | 273.2 | 5.33 | -851.99577626 |
| 216_Si_HSE06_15_SCF_steps_pull_request | 90.1 | 114.7 | 251.7 | 3.79 | -851.99577626 |
| 32_H2O_PBE0_SCF_run_cp2k_master | 9.7 | 10.5 | 31.8 | 1.01 | -551.46491791 |
| 32_H2O_PBE0_SCF_run_pull_request | 5.9 | 5.4 | 22.6 | 0.74 | -551.46491792 |
| 32_H2O_set_up_cp2k_master | 9.8 | 0.8 | 11.5 | 0.93 | -522.61940611 |
| 32_H2O_set_up_pull_request | 5.9 | 1.0 | 7.8 | 0.73 | -522.61940611 |
| 64_Si_set_up_cp2k_master | 20.5 | 1.1 | 23.2 | 0.79 | -237.41420630 |
| 64_Si_set_up_pull_request | 13.3 | 1.4 | 16.3 | 0.70 | -237.41420648 |
