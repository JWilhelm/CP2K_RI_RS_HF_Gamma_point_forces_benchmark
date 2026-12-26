# RI-RS Hartree-Fock exchange at the Γ point: forces, stress and MD

Inputs and outputs for the CP2K pull request "RI-RS Hartree-Fock exchange at the Γ point: forces, stress and MD". It implements the forces and the stress tensor of `DFT%XC%HF%RI_RS` for runs without k-points.

- `finite_differences/`: `RUN_TYPE DEBUG`. CP2K computes the forces and the stress tensor analytically and from energies of displaced atoms (0.002 bohr) and strained cells.
- `nve_32_water/`: MD of 32 H₂O with PBE0 at constant energy, 200 steps of 0.5 fs, with RI-RS in the ADMM basis and with the standard four-centre integrals in the ADMM basis (HFX with ADMM).
- `md_step_time/`: three geometries of an MD run on one node (AMD Milan, 128 cores, 16 MPI ranks with 8 threads), with RI-RS in the ADMM basis and with HFX and ADMM.
- `benchmark_set/`: all 58 tests of the RI-RS benchmark set (https://github.com/JWilhelm/CP2K_RI_RS_benchmark_set) with the current CP2K master and with the pull request; tables in `benchmark_set/RESULTS.md`, figure `benchmark_set/benchmark_set.png`. The sums of the times (6220 and 6207 s) and of the memory (4748 and 4741 GB) are nearly unchanged. Some results change slightly. The changed order of the three-centre integral contractions introduces rounding differences that can be amplified by the grid optimisation. With the same grid and AUTO_RI basis, all 21 Hartree-Fock tests that were compared agree within 1E-12 Ha (`benchmark_set/same_grid`); GW and RPA cannot be compared in this way. Differences of comparable magnitude also occur with the current CP2K master alone when the number of MPI ranks and threads changes. The largest change of a band gap, 0.05 eV for COHSEX of hBN, is in an unphysical empty state far below the valence band; there the other division of ranks and threads changes it by 0.01 eV.
- `tables.py`: writes the tables below from the outputs.

Builds: `finite_differences`, `nve_32_water` and `md_step_time`: CP2K master of 24 December 2026 (f9da830fcc) with an earlier state of the pull request; `benchmark_set`: CP2K master of 25 December 2026 (684e5c5) without and with the pull request. The pull request itself starts from the CP2K master of 26 December 2026 (7e4957a3b9): all 419 RI-RS regtests are correct there. User names, node names and paths in the outputs are replaced by placeholders. The basis sets and potentials are in the `data` folder of CP2K.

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
| fd_he2_ewald_sum | the same with ω = 0.33 bohr⁻¹ (Ewald sum) | `SHORTRANGE` |
| fd_slab_pbe_no_hf | the slab with PBE, without Hartree-Fock exchange (current CP2K master) | none |

The stress of the slab differs by 8.9E-6 Ha from the finite differences, more than in the crystals. PBE without Hartree-Fock exchange gives the same difference (9.4E-6 Ha) for this slab, so it does not come from the exchange.

<!-- tables -->
## Results

Finite differences against analytic forces and stress

| system | force components | largest force difference (Ha/bohr) | sum of all force differences (Ha/bohr) | sum of the nine stress differences (Ha) |
|---|---|---|---|---|
| fd_crystal_mix | 9 | 7.0e-07 | 2.1e-06 | 9.1e-08 |
| fd_crystal_sr | 9 | 7.2e-07 | 2.3e-06 | 4.9e-08 |
| fd_he2_direct_sum | 6 | 0.0e+00 | 0.0e+00 | 3.2e-07 |
| fd_he2_ewald_sum | 6 | 0.0e+00 | 0.0e+00 | 5.7e-07 |
| fd_he8_all | 6 | 3.0e-08 | 7.0e-08 | 2.1e-08 |
| fd_mol_mix | 9 | 7.0e-07 | 2.0e-06 | molecule, no cell |
| fd_slab_pbe_no_hf | 9 | 3.4e-06 | 8.4e-06 | 9.4e-06 |
| fd_slab_sr | 9 | 7.2e-07 | 2.4e-06 | 8.9e-06 |
| fd_water2_all | 6 | 4.3e-07 | 1.4e-06 | 7.1e-08 |
| fd_water3_all | 6 | 7.2e-07 | 1.7e-06 | 1.1e-07 |

Wall time of the third geometry of an MD run and memory per node (16 MPI ranks times the largest peak memory of one rank)

| run | time (s) | memory (GiB) | potential energy of the three geometries (Ha) |
|---|---|---|---|
| 32_H2O_HSE06_four_centre_integrals_admm | 27.8 | 21 | -551.479452040, -551.473998271, -551.463984407 |
| 32_H2O_HSE06_ri_rs_in_admm_basis | 21.7 | 18 | -551.470726866, -551.465276808, -551.455276695 |
| 32_H2O_PBE0_four_centre_integrals_admm | 12.3 | 21 | -551.474539850, -551.469100190, -551.459073198 |
| 32_H2O_PBE0_ri_rs_in_admm_basis | 20.2 | 18 | -551.464917924, -551.459482778, -551.449481789 |
| 64_H2O_HSE06_four_centre_integrals_admm | 56.4 | 30 | -1102.887348309, -1102.878033838, -1102.858894060 |
| 64_H2O_HSE06_ri_rs_in_admm_basis | 80.0 | 41 | -1102.869125144, -1102.859827851, -1102.840732270 |
| 64_H2O_PBE0_four_centre_integrals_admm | 31.6 | 30 | -1102.960704168, -1102.951361294, -1102.932177891 |
| 64_H2O_PBE0_ri_rs_in_admm_basis | 74.3 | 41 | -1102.939810368, -1102.930500023, -1102.911397526 |
| 64_Si_HSE06_four_centre_integrals_admm | 272.8 | 50 | -252.274520202, -252.274608445, -252.274582891 |
| 64_Si_HSE06_ri_rs_in_admm_basis | 63.5 | 20 | -252.273812094, -252.273900286, -252.273874507 |
| 64_Si_PBE0_four_centre_integrals_admm | 83.3 | 52 | -252.349906247, -252.349996789, -252.349972897 |
| 64_Si_PBE0_ri_rs_in_admm_basis | 60.1 | 21 | -252.349483591, -252.349574257, -252.349551058 |
