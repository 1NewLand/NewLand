# Data dictionary — `terres_nouvelles_v0_5.gpkg` (version 0.5, 4 November 2026)

All layers are in WGS 84 (EPSG:4326). Areas in km² are computed on polygons in an equal-area projection (EPSG:6931) unless stated otherwise. Each layer is also provided as CSV in `csv/` (UTF-8, without geometry). Free-text fields (`remarks`, `form`, `status_text`, `observation`, `note`, `reason`) are in French.

## Codes used in several layers

**Genesis** (`genesis`): G1 retreat of a marine-terminating glacier; G2 retreat of a lake-terminating glacier; G3 retreat or thinning of a land-terminating glacier; G4 emergence of a nunatak; G5 ice-shelf collapse; V volcanism (island, lava delta); S sedimentation (delta, bar, atoll accretion); L fall of a lake or closed-sea level; T coseismic uplift; I isostatic uplift; M mud volcano.

**Entity type** (`entity_type`): `island` (land entirely surrounded by water); `attached_land` (new land contiguous with pre-existing land); `zone` (diffuse gain without a mapped outline, e.g. uplifted coast, delta, atoll group).

**Evidence level** (`evidence_level`): A verified by this work on dated images (two sensors or dates); B published with dates in a peer-reviewed source; C agency report, press release or approximate source.

**Island status** (pilot and validation layers): `born` (less than 20 % of the footprint was land at the reference); `revealed_candidate` (land at the reference, then part of a land + glacier-ice body more than three times larger); `preexisting`; `reference_undetermined` (too few reference observations). Nunataks: `new`, `preexisting`, `reference_undetermined`.

**Periods**: reference 1984–1990 (Landsat TM/ETM+ Collection 2 T1 TOA, August–September north of 70° N, July–September between 50° and 70° N, scenes with cloud cover < 40 %); final 2022–2025 (Landsat OLI T1 TOA, same months, the 120 least cloudy scenes).

## `catalogue` (162 points: 156 current, 6 retracted)

Scope: islands of any size and origin; land attached to older land only when it is a new landform built above the former sea or lake level (lava deltas, uplifted shore platforms, accreted sediment, mud-volcano cones, islands tied by a tombolo). Land uncovered along an existing coast by glacier or ice-shelf retreat is not inventoried. `status = retracted` marks an entry shown to be false (not an island, not new land), kept with its reason in `remarks`; retracted entries are left out of all statistics.

| Field | Description |
|---|---|
| `persistent_id` | Persistent identifier (TN-0001 …), never reused |
| `source_id` | Identifier used in the source list or in earlier versions (Z = Ziaja & Ostafin 2019, ZH = Ziaja & Haska 2023, K = Kavan et al. 2025, V = Plank et al. 2026, P_MB = this work, others added in v0.5) |
| `name`, `region` | Name and region (French) |
| `lat`, `lon` | Coordinates in decimal degrees (published centroid unless `coord_precision` says otherwise) |
| `coord_precision` | `publiée (centroïde de la source)`, `approchée (±N km)`, `zone (…)`, `exacte` |
| `genesis`, `entity_type`, `form` | See codes above; `form` is the source's description |
| `year_min`, `year_max` | Interval of emergence or separation as published or as bracketed by this work |
| `since_1972` | True if the entity appeared after 23 July 1972 (start of Landsat 1) |
| `status_text` | Present, disappeared or destroyed, with the last year checked |
| `area_km2` | Published or measured area (empty when not published) |
| `evidence_level`, `image_check` | Evidence level and what this work saw on images |
| `source`, `url` | Bibliographic source and link (DOI when available) |
| `existence` | `published` or first described here |
| `contribution_this_work` | What this work adds (dating contradicted, first dating, confirmation, none) |
| `detected_by` | Method that found the entity (literature, pilot method, global layer) |
| `osm_status`, `osm_detail` | Comparison with OpenStreetMap coastlines on 4 November 2026 |
| `impact_scientific`, `impact_cartographic` | Assessment of novelty and mapping impact |
| `remarks` | Notes (French) |
| `novelty` | `known` (emergence already reported), `first_scientific_report` (the land is on maps, in grey literature or in a dataset, but its emergence is first reported here), `first_report` (no prior mention found) — added in v0.6 |
| `prior_mentions_checked` | For entries that are not `known`: date of the prior-mention search, sources searched and what was found (French) — added in v0.6 |

## `confirming_images` (`data/confirming_images.csv`, 89 rows for 46 entries) — added in v0.12.1

The dated images on which this work checked an entry: image 1 is the last image before the emergence or separation (or the earliest image checked), image 2 the first image after it. Each row is one acquisition date; its rendering is `docs/chips/<persistent_id>_<image>.jpg` (480 × 480 pixels, Web Mercator, centred on the catalogue position).

| Field | Description |
|---|---|
| `persistent_id`, `image` | Entry and image number (1 or 2, in date order) |
| `date` | Acquisition date (UTC), as recorded in `image_check` |
| `sensor` | Satellite and sensor of the scene found in the Landsat Collection 2 or Sentinel-2 archive (Landsat 1–9 MSS, TM, ETM+, OLI; Sentinel-2A, 2B, 2C MSI) |
| `state` | What the image shows at the entry: `under_ice` (under the glacier ice), `in_contact` (in contact with the ice), `island` (surrounded by water), `absent` (no land yet), `present` (land present), `new_coast` (new land along the coast), `nearly_isolated`, `nearly_gone` |
| `scene_ids` | Product identifiers of the scene(s) of that overpass covering the frame, separated by `;` |
| `ee_assets` | The same scenes as Google Earth Engine asset ids (Landsat top-of-atmosphere reflectance, MSS raw numbers, Sentinel-2 level 1C) |
| `chip_side_km` | Width of the rendered square, in km (four times the square root of the area, between 2 and 20 km; 3 km when the area is unknown) |
| `note` | Remarks (French) |

Display: true colour (red, green, blue reflectance 0–0.32, gamma 1.15) for TM, ETM+, OLI and MSI; false colour (near-infrared, red, green; digital numbers 0–140) for MSS. Rows are added by hand (date, sensor family, state) and completed by `tools/make_chips.py`.

## `pilot_new_land` (186 polygons) — Melville Bay pilot, method v0.5

| Field | Description |
|---|---|
| `lab`, `npx` | Component label and number of 30 m pixels |
| `area_km2`, `area_px_km2` | Equal-area polygon area; pixel-count area in EPSG:3413 (smaller by about 2.7 %) |
| `inradius_m` | Largest inscribed radius (width test ≥ 60 m) |
| `ref_epoch`, `ref_years` | Reference period (always E2, 1984–1990, in v0.5) |
| `ref_frac_water`, `ref_frac_ice`, `ref_frac_mix` | Fractions of the polygon classified water, ice, water-ice mixture at the reference |
| `em_mode`, `em_min`, `em_max`, `em_hist`, `em_years`, `frac_nonmono` | Emergence period statistics (only E2 and E8 are computed in v0.5, so `em_years` is 2021–2025 by construction) |
| `n8_med` | Median number of valid final observations |
| `dem_med`, `dem_max` | Median and maximum Copernicus GLO-30 elevation (m) |
| `genesis_hint` | `G` if ice dominated the reference, `W` if water did |
| `flag_shadow` | v0.4 flag (reference water above 60 m); superseded by rule R1 in v0.5 |
| `lon`, `lat` | Representative point |

## `pilot_islands` (163) and `pilot_nunataks` (95)

| Field | Description |
|---|---|
| `area_km2`, `npx`, `land8_strict_frac` | Area, pixels, fraction strictly classified land in 2022–2025 |
| `ring8_water`, `ring8_mix`, `ring8_ice`, `ring8_land`, `ring8_det` | Composition of the ring 60–120 m around the footprint in 2022–2025, and fraction of determined pixels |
| `ring_nodata`, `ring_r1_e8` | Ring fraction without data; ring fraction turned undetermined by rule R1 |
| `old_land_frac`, `ref_undet_frac`, `newland_frac` | Footprint fractions that were land, undetermined, new land at the reference |
| `ref_ring_ice`, `ref_ring_water`, `ref_ring_land`, `ref_ring_undet` | Ring composition at the reference |
| `ref_comp_px`, `ref_comp_ratio`, `ref_comp_edge` | Size of the reference land + glacier-ice body containing the island, ratio to the island, contact with the raster edge (islands only) |
| `ice_adj_km2`, `ice_contact_final` | Largest 2022–2025 ice body touching the ring; True if larger than 50 km² (possible residual attachment) |
| `status` | See codes above |

## `pilot_candidates_check` (13 points)

The 13 pilot islands absent from published lists (v0.4), with the image verdict of 4 November 2026 (`verdict`, `nature`, `observation`, `in_openstreetmap`, French), the v0.4 status and the v0.5 status (`still_born_or_revealed_v05`, `status_v05`).

## `independent_validation` (32 points) and `independent_windows` (32 polygons)

Published glacial islands outside the pilot, used for the pre-registered independent test. `test_set` (main: ≥ 0.5 km² and emergence ≥ 1991; secondary: 0.05–0.5 km²), `evaluable` (≥ 50 % of pixels within 500 m with ≥ 3 reference and final observations), `frac_obs_ok`, `n2_med`, `n8_med`; for each version (`v05_`, `v04_`): `found` (island with status born or revealed within 1 km), `found_any` (any island within 1 km), `any_status`, `any_dist_m`, `n_islands_nr`, `area_km2`, `contact_glace`; `reason` for non-evaluable islands. Windows: square, half-side max(6 km, 2.5 × √area), EPSG:3413.

## `independent_islands_check` (41 points)

Islands with status born or revealed found in the windows more than 1 km from any catalogue entry, checked on Landsat 1984–1990 and Sentinel-2 2022–2025 images: `verdict` (`true`, `false`, `undetermined`), `confidence` (1 or 0.5), `observation` (French).

## `accuracy_sample` (225 points)

Stratified random sample of the pilot (seed 20261104). `stratum`: S1 mapped new land (100 points, 52.1 km²), S2 within 300 m of S1 or possible unmapped change (75 points, 465.6 km²), S3 rest of the domain (50 points, 65,370 km²). `row`, `col`, `x`, `y`: pixel in the pilot grid (EPSG:3413). `ref_class_reading1`, `final_class_reading1`: W water, I grounded ice, L land, U unreadable, read blind on individual scenes. `confidence`, `note`, `mapped_new_land`, `readable`, `reference_new_land`.

## `water_to_land_1984_2021` (44,039 polygons) and `water_to_land_sample_check` (24 points)

Unchanged since v0.4.2: polygons of lost permanent water from JRC Global Surface Water 1.4 aggregated at 300 m (`lost_km2`, `n_px300`), attributes for a provisional genesis (`genesis_provisional`, `rule`, `warning`, `country`, distances, built-up, river, lake and reservoir fractions, `elev`, `tile`), evidence level C. **All causes**: natural genesis was correct for only 6 of 18 sampled entities.

## Rasters in `data/`

- `pilot_core_bf2_packed.tif` (int32, EPSG:3413, 30 m, 7920 × 9004): bits 0–5 final observations (capped at 63), 6–8 reference class, 9–20 elevation (m), 24–26 final class, 27–30 reference observations (capped at 15). Classes: 0 undetermined, 1 water, 2 ice, 3 land, 4 water-ice mixture.
- `pilot_aux05.tif` (int32, same grid): bits 0–6 slope (degrees), 7 DEM water mask, 8 ice around 2000 (GIMP or RGI 7), 9–14 reference water observations, 15–20 reference valid observations, 21–26 reference ice observations.
- `windows/win_<id>.tif`: band 1 as the packed pilot raster, band 2 as the auxiliary raster, for each validation window.

## v0.7 layers (Greenland screening, 10 November 2026)

`data/v07/islands_v07.geojson` holds every island found in 2022–2025 in the screened tiles (coastal zone where the ocean lies within 2 km of the GIMP 2000 ice mask), with its v0.7 history. `data/v07/candidates_v07.csv` holds the candidates with the verdict of their visual verification, `validation/v07/verification_v07.csv` the verification register itself, and `data/v07/tiles_v07.csv` the status of each of the 570 tiles: `calculee` (computed whole), `calculee_sous_tuiles` (computed as four sub-tiles, or sub-tiles of sub-tiles, after a memory error), `partielle` (one or more sub-tiles still missing; the islands of the computed parts are included) or `non_calculee`. `data/first_reports_outlines_v0.12.0.geojson` (WGS 84) holds the outlines of the 18 current first reports (16 polygons from the v0.7 classification at 30 m, 2 points), and replaces for publication `data/v07/first_reports_v07.geojson` (EPSG:3413 coordinates without a declared CRS, two corrupt outlines), which holds the outline (polygon of the v0.7 method, or a point when the method did not isolate the land) of every island whose emergence is first reported by this project, plus the two islands reclassified as `known` in 0.7.1, with `persistent_id`, `novelty`, `genesis`, `area_km2`, `year_min`, `year_max` (visual dating), `last_seen_year`, `glacier`, the v0.7 status, per-epoch states and automatic window, and `kavan_m` (distance in metres to the nearest line of the 2000–2020 new-coastline dataset of Kavan et al. 2025); the same islands are described one by one in `validation/v07/ILES_NOUVELLES_v07.md`.

| Field | Description |
|---|---|
| `island_id` | Stable identifier from the centroid position, `V7N<lat×1000>W<lon×1000>` (about 100 m) |
| `tile`, `pass` | Screening tile (`F<x>,<y>`: 30 km core at 30 m; `L<x>,<y>`: 100 km core at 90 m for islands of 2 km² or more) |
| `area_km2`, `lat`, `lon` | Area of the 2022–2025 footprint (land and grounded ice) and centroid |
| `status` | `nee` (footprint was water or floating ice at the reference), `revelee` (connected to the mainland by rock or grounded ice), `contact_glace` (connected only through persistent ice on water), `a_verifier`, `nouvelle_tardive` (no readable reference but later attached), `preexistante`, `reference_indeterminee`, `contact_faible`, `lecture_insuffisante` (fewer than three readable epochs) |
| `ref_epoch` | First readable reference epoch: R84 (1984–1990), R91 (1991–1995) or R96 (1996–2002) |
| `states` | State per epoch R84, R91, R96, L03, L08, L13, L18: `abs`, `join`, `contact`, `iso`, `trace`, `mix`, `nd` |
| `separation`, `sep_from`, `sep_to` | Automatic separation bracket (indicative only; catalogue dates come from visual verification) |
| `transient_contact` | Epochs after separation with ice contact again (sea ice, mélange) |
| `genese` | `degagee_glace` (footprint under ice at the reference), `detachee` (rock connected, then separated), `emergee` (footprint was water) |
| `priority` | Verification priority P1–P3 |
| `triage` | Verification signal set after the freeze: `glace_flottante_probable`, `pont_de_roche_seulement`, `melange_probable` (see `protocol/PROTOCOLE.md`) |
| `f_sea`, `f_open`, `f_amb`, `r_det` | Final ring (30–120 m): share of sea including floating ice, of open water, of ambiguous ice, and readable share |
| `f_wbm`, `pers` | Share of the footprint inside the DEM water mask; share of the footprint with at least two readable final years |
| `catalogue` | Catalogue entry within 500 m plus the equivalent radius, if any |

Verification (`validation/v07/verification_v07.csv`): `verdict` is `confirmee`, `rejetee` or `a_verifier`; `v1_isolated` (water, open or with drifting ice, all around the island on two recent clear scenes), `v2_attached_at_reference` (ice or rock link on the first clear scene), `v3_visual_separation` (bracket read on the series), `scenes`, `notes`, `sheet` (image in `validation/v07/sheets/`), `reader`.
