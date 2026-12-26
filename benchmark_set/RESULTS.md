# All 58 tests of the RI-RS benchmark set

Current CP2K master (684e5c5) against the pull request, both on the same Otus node (24 MPI ranks x 8 threads), one test after the other.

| test | time before (s) | time after (s) | memory before (GB) | memory after (GB) | energy difference (Ha) |
|---|---|---|---|---|---|
| HSE06_Si_aug-DZVP_k8 | 155.4 | 155.8 | 68 | 68 | -3.9e-07 |
| HSE06_Si_aug-DZVP_k16 | 64.4 | 64.7 | 61 | 61 | -6.3e-07 |
| HSE06_Si_sheared_aug-DZVP_k5 | 85.8 | 86.1 | 29 | 25 | 1.3e-12 |
| HSE06_Si8_aug-DZVP_k3 | 158.4 | 161.0 | 161 | 162 | -1.8e-06 |
| HSE06_Si_aug-DZVP_k4_numeric | 113.6 | 113.8 | 30 | 30 | -5.9e-07 |
| HSE06_Si_aug-DZVP_k4_cell_opt | 248.6 | 248.6 | 55 | 55 | -1.2e-10 |
| HSE06_Si216_aug-DZVP_Gamma | 55.1 | 55.8 | 96 | 95 | -1.1e-04 |
| HSE06_NaCl_aug-DZVP_k8 | 75.3 | 75.3 | 40 | 39 | 5.4e-06 |
| HSE06_NaCl_sheared_DZVP_k4 | 5.4 | 5.4 | 11 | 11 | 2.7e-05 |
| HSE06_NaCl_aug-DZVP_k8_2_threads | 94.9 | 94.6 | 122 | 121 | 6.9e-07 |
| HSE06_Kr_aug-TZVP_k6 | 231.5 | 225.0 | 191 | 191 | -3.7e-07 |
| HSE06_MoS2_aug-DZVP_k9_numeric | 35.8 | 36.0 | 36 | 36 | 1.9e-05 |
| HSE06_Al_metal_aug-TZVP_k12 | 360.6 | 360.3 | 119 | 124 | -1.6e-08 |
| HSE06_Fe_UKS_TZVP_k8 | 213.8 | 218.6 | 128 | 127 | 1.9e-05 |
| PBE0_Si_aug-DZVP_k8_energy | 33.3 | 33.5 | 46 | 46 | -4.5e-07 |
| PBE0_Al_metal_aug-DZVP_k12_full_SCF | 94.9 | 94.5 | 36 | 35 | 1.1e-12 |
| PBE0_ADMM_Si_TZVP_k20 | 57.5 | 57.6 | 50 | 50 | 3.1e-07 |
| PBE0_ADMM_MgO_aug-TZVP_k12 | 31.8 | 32.0 | 39 | 39 | 2.2e-05 |
| PBE0_ADMM_C_DZVP_k16_by_Growl_1 | 38.6 | 38.7 | 48 | 48 | 1.6e-06 |
| PBE0_ADMM_Si_DZVP_k16_by_Growl_2 | 22.7 | 22.7 | 36 | 40 | 1.3e-07 |
| PBE0_ADMM_Li_metal_TZVP_k16_by_Growl_3 | 36.2 | 36.5 | 73 | 73 | 1.0e-06 |
| PBE0_ADMM_NaCl_TZVP_k8_by_Growl_4 | 18.0 | 17.9 | 191 | 191 | -1.6e-05 |
| wB97X-D_ADMM_CO2_DZVP_k6_by_Growl_5 | 11.5 | 11.6 | 52 | 54 | -1.0e-05 |
| PBE0_ADMM_CaSO4_DZVP_k5_by_Growl_6 | 22.6 | 22.3 | 66 | 67 | -5.5e-05 |
| HSE06_ADMM_TiO2_TZVP_k8_by_Growl_7 | 41.7 | 41.5 | 209 | 209 | 6.7e-05 |
| HSE06_ADMM_ZnO_DZVP_k12_by_Growl_8 | 24.2 | 24.3 | 76 | 76 | 1.3e-04 |
| HSE06_ADMM_NiO_UKS_DZVP_k8_by_Growl_9 | 39.6 | 39.2 | 62 | 52 | 4.8e-05 |
| HSE06_ADMM_MnO2_UKS_DZVP_k10_by_Growl_10 | 25.0 | 24.8 | 53 | 53 | 6.0e-06 |
| HSE06_ADMM_NaMnO2_UKS_DZVP_k10_by_Growl_11 | 42.9 | 42.5 | 75 | 69 | -1.2e-05 |
| HSE06_ADMM_NaLi0.33Mn0.67O2_UKS_TZVP_k4_by_Growl_12 | 138.4 | 137.3 | 174 | 174 | 5.9e-05 |
| PBE0_H2O64_TZV2P_Gamma | 440.0 | 425.9 | 40 | 39 | 6.5e-04 |
| GW_Si_aug-DZVP_k12 | 75.6 | 75.5 | 151 | 158 | -1.4e-14 |
| GW_Si_aug-TZVP_k8 | 242.4 | 242.0 | 166 | 168 | 6.0e-14 |
| GW_GaAs_aug-DZVP_k6 | 47.7 | 47.5 | 46 | 44 | -2.8e-14 |
| GW_WSe2_aug-TZVP_k12 | 168.6 | 168.2 | 105 | 120 | 4.4e-13 |
| GW_MoS2_aug-SZV_k16 | 23.3 | 23.6 | 61 | 62 | -1.4e-13 |
| GW_ZrO2_aug-SZV_k2 | 328.3 | 325.2 | 54 | 57 | -1.1e-13 |
| GW_Al_metal_aug-DZVP_k12 | 19.4 | 19.5 | 44 | 37 | 2.7e-15 |
| GW_Al_metal_aug-DZVP_k24 | 73.8 | 73.5 | 295 | 280 | 1.8e-15 |
| GW_MgO_all-electron_def2-TZVP_k4 | 86.1 | 86.1 | 26 | 26 | -2.8e-13 |
| GW_ZnO_all-electron_def2-TZVP_k4 | 71.0 | 71.3 | 25 | 25 | 2.3e-13 |
| GW_MoS2_3x3_aug-SZV_Gamma | 37.1 | 34.0 | 19 | 19 | -1.9e-12 |
| GW_MoS2_4x4_aug-SZV_Gamma | 44.1 | 41.7 | 29 | 29 | -1.1e-12 |
| GW_pentacene_all-electron_aug-cc-pVTZ | 145.6 | 144.6 | 48 | 48 | 1.7e-10 |
| evGW0_Si_aug-DZVP_k9 | 73.6 | 72.8 | 55 | 55 | -3.6e-15 |
| COHSEX_hBN_aug-DZVP_Gamma | 41.7 | 41.7 | 36 | 36 | 1.7e-13 |
| RPA_Si_ccGRB-Q_k8 | 63.2 | 63.0 | 92 | 91 | -8.6e-07 |
| RPA_Al_metal_ccGRB-Q_k8 | 129.6 | 129.8 | 80 | 83 | -1.0e-05 |
| RPA_H2O64_DZVP_Gamma | 70.2 | 68.9 | 26 | 29 | 1.6e-04 |
| RPA_H2O16_cluster_all-electron_def2-TZVP | 38.7 | 38.1 | 40 | 40 | -6.7e-04 |
| RPA_forces_Si_ccGRB-T_k6 | 108.5 | 111.5 | 78 | 76 | -3.5e-11 |
| RPA_forces_Si_ccGRB-D_k4_numeric | 21.6 | 21.8 | 24 | 24 | 2.5e-12 |
| RPA_forces_Al_metal_ccGRB-T_k10 | 96.1 | 96.1 | 65 | 65 | -4.7e-11 |
| RPA_forces_Mg_metal_QZ-RPA_k4 | 410.8 | 410.0 | 245 | 246 | 8.1e-08 |
| RPA_forces_Li_UKS_metal_QZ-RPA_k8 | 526.2 | 538.9 | 248 | 246 | 9.6e-07 |
| RPA_forces_LiH_all-electron_def2-TZVP_k4 | 122.5 | 121.6 | 49 | 49 | 7.1e-08 |
| RPA_forces_hBN_ccGRB-Q_k12 | 97.7 | 97.3 | 125 | 125 | -8.1e-10 |
| RPA_forces_polyacetylene_ccGRB-Q_k16 | 38.8 | 39.1 | 46 | 43 | 2.2e-09 |
| **sum** | 6220 | 6207 | 4748 | 4741 | |

# The same grid: Hartree-Fock tests whose results changed

Both versions read the grid and the AUTO_RI basis of one run of the current CP2K master (`RESTART_FILE_NAME`).

| test | current CP2K master (Ha) | pull request (Ha) | difference (Ha) |
|---|---|---|---|
| HSE06_ADMM_MnO2_UKS_DZVP_k10_by_Growl_10 | -134.837390019284 | -134.837390019284 | 0.0e+00 |
| HSE06_ADMM_NaLi0.33Mn0.67O2_UKS_TZVP_k4_by_Growl_12 | -907.645309971900 | -907.645309971900 | 0.0e+00 |
| HSE06_ADMM_NaMnO2_UKS_DZVP_k10_by_Growl_11 | -365.828733659996 | -365.828733659996 | 0.0e+00 |
| HSE06_ADMM_NiO_UKS_DZVP_k8_by_Growl_9 | -369.661647689717 | -369.661647689717 | 1.1e-13 |
| HSE06_ADMM_TiO2_TZVP_k8_by_Growl_7 | -358.595722813695 | -358.595722813695 | 0.0e+00 |
| HSE06_ADMM_ZnO_DZVP_k12_by_Growl_8 | -154.567124605751 | -154.567124605751 | 5.7e-14 |
| HSE06_Fe_UKS_TZVP_k8 | -123.077349766098 | -123.077349766098 | 0.0e+00 |
| HSE06_Kr_aug-TZVP_k6 | -18.456977965627 | -18.456977965627 | 3.6e-15 |
| HSE06_MoS2_aug-DZVP_k9_numeric | -88.362430796053 | -88.362430796053 | 1.4e-14 |
| HSE06_NaCl_aug-DZVP_k8 | -63.170624921558 | -63.170624921558 | -2.6e-13 |
| HSE06_NaCl_aug-DZVP_k8_2_threads | -63.170625643524 | -63.170625643523 | 8.5e-14 |
| HSE06_NaCl_sheared_DZVP_k4 | -63.102155502461 | -63.102155502461 | 2.1e-14 |
| HSE06_Si8_aug-DZVP_k3 | -31.553308876143 | -31.553308876143 | -7.1e-14 |
| PBE0_ADMM_C_DZVP_k16_by_Growl_1 | -11.389366867474 | -11.389366867474 | 5.3e-15 |
| PBE0_ADMM_CaSO4_DZVP_k5_by_Growl_6 | -333.681704686306 | -333.681704686306 | -5.7e-14 |
| PBE0_ADMM_Li_metal_TZVP_k16_by_Growl_3 | -14.962281508294 | -14.962281508294 | -1.8e-15 |
| PBE0_ADMM_MgO_aug-TZVP_k12 | -79.543224890648 | -79.543224890648 | 2.8e-14 |
| PBE0_ADMM_NaCl_TZVP_k8_by_Growl_4 | -252.676330942984 | -252.676330942984 | 0.0e+00 |
| PBE0_ADMM_Si_DZVP_k16_by_Growl_2 | -7.890735821229 | -7.890735821229 | 1.8e-15 |
| PBE0_ADMM_Si_TZVP_k20 | -7.886416362325 | -7.886416362325 | 1.8e-15 |
| wB97X-D_ADMM_CO2_DZVP_k6_by_Growl_5 | -151.037289703873 | -151.037289703873 | 1.1e-13 |

# The memory of four tests, measured three times (GB)

| test | current CP2K master | pull request |
|---|---|---|
| GW_WSe2_aug-TZVP_k12 | 105, 120, 120 | 120, 107, 112 |
| GW_ZrO2_aug-SZV_k2 | 54, 57, 57 | 57, 55, 57 |
| PBE0_ADMM_Si_DZVP_k16_by_Growl_2 | 36, 36, 40 | 40, 38, 40 |
| RPA_H2O64_DZVP_Gamma | 26, 26, 29 | 29, 31, 25 |

# The current CP2K master alone with 48 MPI ranks x 4 threads

Largest change of an energy (Ha) and of a band edge or gap (eV) against the current CP2K master with 24 x 8.

| test | pull request, 24 x 8 | current CP2K master, 48 x 4 |
|---|---|---|
| COHSEX_hBN_aug-DZVP_Gamma | 0.050 eV | 0.010 eV |
| GW_MgO_all-electron_def2-TZVP_k4 | 0.003 eV | 0.038 eV |
| GW_MoS2_3x3_aug-SZV_Gamma | 0.002 eV | 0.003 eV |
| HSE06_ADMM_MnO2_UKS_DZVP_k10_by_Growl_10 | 6.0e-06 Ha | 1.6e-05 Ha |
| HSE06_ADMM_NaLi0.33Mn0.67O2_UKS_TZVP_k4_by_Growl_12 | 5.9e-05 Ha | 1.6e-05 Ha |
| HSE06_ADMM_NaMnO2_UKS_DZVP_k10_by_Growl_11 | 1.2e-05 Ha | 2.1e-05 Ha |
| HSE06_ADMM_NiO_UKS_DZVP_k8_by_Growl_9 | 4.8e-05 Ha | 6.1e-05 Ha |
| HSE06_ADMM_TiO2_TZVP_k8_by_Growl_7 | 6.7e-05 Ha | 3.6e-05 Ha |
| HSE06_ADMM_ZnO_DZVP_k12_by_Growl_8 | 1.3e-04 Ha | 2.1e-04 Ha |
| HSE06_Fe_UKS_TZVP_k8 | 1.9e-05 Ha | 4.0e-06 Ha |
| HSE06_Kr_aug-TZVP_k6 | 3.7e-07 Ha | 2.4e-07 Ha |
| HSE06_MoS2_aug-DZVP_k9_numeric | 1.9e-05 Ha | 9.9e-06 Ha |
| HSE06_NaCl_aug-DZVP_k8 | 5.4e-06 Ha | 4.8e-06 Ha |
| HSE06_NaCl_aug-DZVP_k8_2_threads | 6.9e-07 Ha | 4.5e-12 Ha |
| HSE06_NaCl_sheared_DZVP_k4 | 2.7e-05 Ha | 4.0e-05 Ha |
| HSE06_Si8_aug-DZVP_k3 | 1.8e-06 Ha | 4.2e-07 Ha |
| PBE0_ADMM_C_DZVP_k16_by_Growl_1 | 1.6e-06 Ha | 5.6e-06 Ha |
| PBE0_ADMM_CaSO4_DZVP_k5_by_Growl_6 | 5.5e-05 Ha | 3.8e-05 Ha |
| PBE0_ADMM_Li_metal_TZVP_k16_by_Growl_3 | 1.0e-06 Ha | 1.6e-06 Ha |
| PBE0_ADMM_MgO_aug-TZVP_k12 | 2.2e-05 Ha | 1.5e-05 Ha |
| PBE0_ADMM_NaCl_TZVP_k8_by_Growl_4 | 1.6e-05 Ha | 4.3e-05 Ha |
| PBE0_ADMM_Si_DZVP_k16_by_Growl_2 | 1.3e-07 Ha | 1.8e-07 Ha |
| PBE0_ADMM_Si_TZVP_k20 | 3.1e-07 Ha | 6.7e-07 Ha |
| PBE0_H2O64_TZV2P_Gamma | 6.5e-04 Ha | 4.1e-04 Ha |
| RPA_Al_metal_ccGRB-Q_k8 | 1.0e-05 Ha | 5.1e-06 Ha |
| RPA_H2O16_cluster_all-electron_def2-TZVP | 6.7e-04 Ha | 1.7e-03 Ha |
| RPA_H2O64_DZVP_Gamma | 1.6e-04 Ha | 1.6e-03 Ha |
| RPA_forces_LiH_all-electron_def2-TZVP_k4 | 7.1e-08 Ha | 2.6e-09 Ha |
| RPA_forces_Li_UKS_metal_QZ-RPA_k8 | 9.6e-07 Ha | 7.1e-08 Ha |
| wB97X-D_ADMM_CO2_DZVP_k6_by_Growl_5 | 1.0e-05 Ha | 1.1e-05 Ha |
