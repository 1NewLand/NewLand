# NewLand — natural land emerged since 1972

NewLand is an open, versioned inventory of natural land that appeared on Earth after 23 July 1972 (launch of Landsat 1): islands born from the sea or revealed by retreating glaciers, volcanic islands and lava deltas, deltas and bars, land exposed by falling lake or closed-sea levels, and coasts raised by earthquakes or isostatic rebound. Reclaimed land and artificial islands are excluded.

It has two parts:

- **The catalogue** (`data/catalogue.csv`, also as GeoJSON): one row per land, with its location, origin, dates, status, area, source and evidence level. Every entry has a persistent identifier (`TN-0001`, …) that is never reused or deleted.
- **Systematic inventories** (published with each release): maps of new land and new islands produced by a documented satellite method. A method may add entries by itself only in regions where it passed an independent accuracy test fixed in advance (see `protocol/PROTOCOLE.md`); none has so far, so the inventories serve as screening lists whose candidates enter the catalogue only after a dated visual check. The current one is the v0.7.0 screening of the ice–ocean margin of Greenland (`data/v07/`).

**Status (v0.12.0, 6 December 2026).** The catalogue holds 162 entries: 156 current ones (135 islands, 11 new lands attached to older land, 10 diffuse zones) and 6 retracted entries kept for the record (TN-0110, shown on 6 December 2026 to be land attached to the coast, and five islets north of Greenland shown in 2025 to be grounded icebergs). No version of the satellite detection method has passed its pre-registered test: v0.7.0 found 16 of the 26 published islands of its validation set (threshold 21, `validation/v07/RESULTATS_v07.md`), the test of v0.8.0 was inconclusive, and v0.11.0 found 3 of 11 independently published islands (27 %, `validation/v011/RESULTATS_TEST_v011.md`); the six tests are summarised in `validation/SCREENING_TESTS.md`. The methods are therefore used only to screen candidates: a candidate enters the catalogue only after a dated visual check, and the catalogue also grows through published sources (peer-reviewed papers, naming authorities, agencies, press), each entry carrying its evidence level.

**Scope.** Islands of any size and origin are included when their emergence after 23 July 1972 is documented or checked on dated images. Land attached to older land is included only when it is a new landform built above the former sea or lake level (lava deltas, uplifted shore platforms, accreted sediment, mud-volcano cones, islands tied by a tombolo). Land merely uncovered along an existing coast by the retreat of a glacier or an ice shelf is not inventoried (the new-coastline dataset of Kavan et al. 2025 covers it for the Northern Hemisphere), nor are reclaimed land and artificial islands.

**First reports.** The field `novelty` says whether the emergence of each land was already reported (`known`), or is reported here for the first time although the land appears on a map, in grey literature or in a dataset (`first_scientific_report`), or appears nowhere (`first_report`). `prior_mentions_checked` records what was searched, when, and what was found. Eighteen entries are first reports, all `first_scientific_report`: seventeen islands in front of Greenland glaciers (TN-0089, TN-0107 to TN-0109, TN-0111 to TN-0114, TN-0116 to TN-0118, TN-0120 to TN-0125), read on dated images by an AI reader and checked visually by the author on ArcticDEM and Google Earth (28 November 2026), four of them re-checked on Sentinel-2 and Landsat after the author's remarks (6 December 2026: coordinates of TN-0089 and dating of TN-0112 corrected, TN-0111 and TN-0113 confirmed); and one islet in Barry Arm, Alaska (TN-0127), checked by the author on 6 December 2026. Two former first reports were withdrawn on 6 December 2026: TN-0110 is land attached to the coast (`retracted`), and TN-0126 (Novaya Zemlya) had been announced in 2018 by a Russian school project (now `known`). Each Greenland first report is described in `validation/v07/ILES_NOUVELLES_v07.md`; the list with its checks is `data/first_reports_v0.12.0.csv` and the outlines are in `data/first_reports_outlines_v0.12.0.geojson` (WGS 84). The re-checks of 6 December 2026 are in `validation/v012/`. Candidates still being checked, including published mentions not yet located, are listed in `data/candidates_to_verify.csv` and, for the v0.7 screening, in `data/v07/candidates_v07.csv` (verdict `a_verifier`).

Interactive map: https://1newland.github.io/NewLand/ (`docs/index.html`, static site for GitHub Pages: every entry with its dates, status, evidence and sources; for the 46 entries checked on dated images, the very Landsat and Sentinel-2 scenes used for the check, before and after, with a slider), with a companion Earth Engine viewer that opens the same scenes at full resolution and any other year since 1972 (`docs/ee/newland_viewer.js`, https://cellular-arbor-456819-f9.projects.earthengine.app/view/new-land). How to publish and update both: `docs/README_MAP.md`.

## How it is kept up to date

Updates follow written rules (`MAINTENANCE.md`) and automatic checks, not an AI system:

- a monthly watch of volcano bulletins, agency releases and journals, with every candidate logged as an issue and checked on dated satellite images before it is added;
- an annual release after each August–September acquisition season, re-checking the status of existing entries and the candidates to verify; the frozen v0.7.0 screening of Greenland is re-run with the final window shifted by one year, and its new candidates are checked on dated images like any other report (no detection method adds entries by itself, since none has passed its test);
- every change goes through a pull request; `tools/validate.py` checks the catalogue against `schema/catalogue.schema.json` and the project rules on every push;
- each release is archived on Zenodo with its own DOI under one concept DOI.

Anyone can report a new land or an error with the issue forms (`CONTRIBUTING.md`).

## Files

| Path | Content |
|---|---|
| `data/catalogue.csv`, `data/catalogue.geojson` | The catalogue (UTF-8; GeoJSON built from the CSV) |
| `data/id_registry.txt` | Every identifier ever issued (append-only) |
| `schema/catalogue.schema.json` | Field definitions, types, allowed values |
| `datapackage.json` | Frictionless Data Package descriptor |
| `DATA_DICTIONARY.md` | Field definitions in prose, codes, layers of the systematic inventories |
| `protocol/` | Pre-registered protocol and its successive versions, with SHA-256 fingerprints |
| `pipeline/` | Earth Engine and Python code of the detection methods (v0.6.1 as frozen for its test; v0.7.0 as frozen for the Greenland screening, with the tile lists) |
| `test_v06/` | Independent test of v0.6.1: sample, sealed blind reading, reading sheets, outputs, results and the non-blind review |
| `data/v07/` | Greenland screening v0.7.0: every island seen in 2022–2025 with its history (`islands_v07.geojson`), the candidates with their verification (`candidates_v07.csv`), the verification register and the status of each tile |
| `validation/v07/` | Pre-registered validation set, verification register, re-reading of the validation disagreements, prior-mention records, image strips and the results (`RESULTATS_v07.md`) |
| `validation/` | Prior-mention checks (OpenStreetMap, literature), the prior-art audit of the method, dated image series of the first reports |
| `data/candidates_to_verify.csv` | Lands seen on images or mentioned in sources but not yet confirmed or located, with the evidence so far and the next step |
| `data/first_reports_v0.12.0.csv`, `data/first_reports_outlines_v0.12.0.geojson` | The 18 first reports with their checks, and their outlines in WGS 84 (16 polygons, 2 points) |
| `data/catalogue.gpkg` | The catalogue as a GeoPackage (EPSG:4326) |
| `data/confirming_images.csv`, `docs/chips/` | The dated images used to check 46 entries (date, sensor, state seen, scene identifiers, Earth Engine assets) and their renderings for the map (`tools/make_chips.py`) |
| `validation/v012/` | Re-checks of 6 December 2026: islands flagged by the author, prior mentions, official place names, completeness sweep |
| `tools/` | Validation and build scripts (standard-library Python); `update_v012.py` applies the changes of version 0.12.0 |
| `validation/SCREENING_TESTS.md` | Summary of the six pre-registered tests of the screening, with their intervals |
| `validation/v08/`, `validation/v011/` | Reading sheet of the v0.8.0 test; framework, reference lists and journal of the v0.11.0 test |
| `docs/` | Web map: `index.html`, `catalogue.geojson` (written by `tools/build.py`), `site_config.json` (version and addresses), `land.json` (coastline fallback, GSHHG), `vendor/leaflet-1.9.4/` (Leaflet, BSD 2-Clause), `.nojekyll`; publishing and update guide `README_MAP.md` |
| `docs/ee/` | Earth Engine viewer: `viewer_template.js` and `newland_viewer.js` (template with the catalogue and the check images embedded, written by `tools/build.py`) |
| `docs/paper_v012/` | Draft of the data article (`manuscript_v0.12.0.md`), its figures and the statistics they show (`stats_v0120.json`) |
| `AI_DECLARATION.md` | How an AI assistant was used (code, first image readings, searches), how it was checked, and the main prompts |
| `CHANGELOG.md`, `MAINTENANCE.md`, `CONTRIBUTING.md` | Changes by version; rules for updates and first reports; how to report a new land or an error |
| `CITATION.cff`, `.zenodo.json`, `LICENSE`, `LICENSE-DATA` | Citation and archive metadata; licences (code MIT, data CC BY 4.0) |
| `.github/` | Issue forms (new land, correction) and the validation workflow run on every change |
| `REPRISE.md` | Working notes of the author's sessions (in French) |

## Licences and citation

Data: Creative Commons Attribution 4.0 (`LICENSE-DATA`). Code: MIT (`LICENSE`). Please cite the version you used, with its DOI (`CITATION.cff`).
