# Independent test of NewLand v0.6.1 (Greenland marine glacier margins)

Pre-registered in `protocol/PROTOCOLE.md` (entries v0.6, v0.6.1 and the seal of 9 November 2026). Result: **fail**.

| File | Content |
|---|---|
| `sample_cells.csv`, `design.json`, `frame_cells.csv` | Sampling frame (850 cells after exclusions), strata A (402) and B (448), the 60 cells drawn (seed 20261108) |
| `releve_lecteur1.csv`, `LECTURE.md` | Blind reading (reader 1), sealed before the method was run; fingerprints in `protocol/preregistration/` |
| `labels*.json`, `planches/` | Scene dates and the image sheets used for the reading (TM 1984–1990, Sentinel-2 2022–2025, 1 km grid) |
| `raw/SHA256_windows.txt` | Fingerprints of the 35 input windows (668 × 668 pixels at 30 m, EPSG:3413), regenerated in Earth Engine by `TN.testWinImg` in `pipeline/ee/tn_lib.js` |
| `out/win_XX.gpkg` | Output of the frozen method for each window (layer `e8_islands`) |
| `resultats_test_v06.json`, `correspondances.csv`, `detections_sans_correspondance.csv`, `cellules_evaluation.csv` | Estimation by `pipeline/python/evaluate_test_v06.py` |
| `revue_non_aveugle/` | Review of the errors after the verdict, with the method's outlines in view (not blind) |

To reproduce: export the windows with `TN.testWinImg` into `test_v06/raw/win_XX.tif`, then, from a working copy where `PROTOCOLE.md` and `scripts/` (the files of `pipeline/python` and `pipeline/ee/tn_lib.js`) sit at the root, run `python3 scripts/run_test_v06.py` (it refuses to run if the code fingerprints differ from the protocol) and `python3 scripts/evaluate_test_v06.py`.
