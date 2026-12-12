# Pre-registered tests of the NewLand screening (versions 0.5 to 0.11)

The satellite screening (Google Earth Engine; Landsat 5 TM composites of 1984–1990 against Landsat 8 OLI and Sentinel-2 composites of 2022–2025) was evaluated six times. For each test the rules, the reference set and the pass threshold were written down and fingerprinted (SHA-256) before any computation in the test area. The screening failed five tests and one was inconclusive. It is therefore used only as a source of candidates: no candidate enters the catalogue without a check on dated images, and the catalogue makes no completeness claim.

This file replaces Table 2 of the draft manuscript of version 0.11.1.

| Version | Test | Result (95 % interval) | Pre-registered criterion | Verdict |
|---|---|---|---|---|
| 0.5 | Recall: 26 published islands outside the Melville Bay pilot | 18/26, 69 % (Wilson 50–83 %) | ≥ 80 % | failed |
| 0.5 | Melville Bay pilot, stratified accuracy assessment (Olofsson et al. 2014) | user's accuracy 90 %, producer's accuracy 41 % for new land | — | map precise but incomplete |
| 0.6.1 | Blind reading of 60 random cells | recall 0/1 (Wilson 0–79 %), precision 0/3 (Wilson 0–56 %) | ≥ 0.8 for each | failed |
| 0.7.0 | Recall: 26 published Greenland islands separated after 1990 | 16/26, 62 % (Wilson 43–78 %) | ≥ 21/26 | failed |
| 0.7.0 | Visual check of the Greenland candidates without a warning flag (measurement, not a test) | 30 islands among 201 candidates read, 15 % (Wilson 11–21 %) | — | — |
| 0.8.0 | Recall outside Greenland | only 2 usable reference islands | — | inconclusive |
| 0.10.0 | Precision: 40 random 30 km cells, Southern Hemisphere | 2/30, 7 % (Wilson 2–21 %) | ≥ 70 % | failed |
| 0.11.0 | Recall: 11 islands named by SCAR and the Norwegian Polar Institute, never used in development | 3/11, 27 % (Clopper–Pearson 6–61 %) | ≥ 80 % | failed |

**Main causes of error.** Snow-covered islands, sea ice or fjord ice at the reference date, hazy reference scenes and channels narrower than a Landsat pixel. In the 0.11.0 test, seven of the eight misses arose at the first stage, which compares the Landsat epochs.

**Note on the 0.10.0 interval.** The interval is recomputed here as a Wilson score interval (2–21 %). The value given in the drafts of version 0.11.1 (2–24 %) could not be traced after the loss of the 0.10 working files (`REPRISE.md`); the verdict does not change.

**Records.** `protocol/PROTOCOLE.md` and `protocol/preregistration/` (frameworks and fingerprints), `validation/v07/RESULTATS_v07.md`, `validation/v011/CADRE_TEST_v011.md` and `validation/v011/RESULTATS_TEST_v011.md`.

## References

Clopper, C.J. & Pearson, E.S. 1934: The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 26, 404–413. https://doi.org/10.1093/biomet/26.4.404

Olofsson, P., Foody, G.M., Herold, M., Stehman, S.V., Woodcock, C.E. & Wulder, M.A. 2014: Good practices for estimating area and assessing accuracy of land change. Remote Sensing of Environment 148, 42–57. https://doi.org/10.1016/j.rse.2014.02.015

Wilson, E.B. 1927: Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association 22, 209–212. https://doi.org/10.1080/01621459.1927.10502953
