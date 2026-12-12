# Maintenance procedure

The catalogue is kept up to date by people following written rules, with automatic checks on every change. No step depends on an AI system. This file is the checklist the maintainer follows; it is also what a reviewer or a successor needs to continue the work.

## Principles

1. **Nothing is deleted.** An entry shown to be false gets `status = retracted` and the reason in `remarks`. Its identifier is never reused (`data/id_registry.txt` is append-only and `tools/validate.py` enforces it).
2. **Every entry has evidence.** Level A: checked by the project on dated satellite images (at least two dates bracketing the appearance). Level B: peer-reviewed source with dates. Level C: agency report, press release or approximate source.
3. **Methods change only through the protocol.** A detection method may be modified only by a new entry in `protocol/PROTOCOLE.md`, written before the new method is run, and it may be applied to new regions only after it has passed an independent test with criteria fixed in advance.
4. **Every change is reviewed.** Changes are made by pull request; the `validate` workflow must pass before merging.

## Monthly watch (about one hour, first week of each month)

Check the following sources for land that appeared since the last watch, and log every candidate as an issue with the *Report new land* form (label `to-verify`):

| Origin | Source | Address |
|---|---|---|
| Volcanic islands, lava deltas | Smithsonian Global Volcanism Program, Weekly Volcanic Activity Report | https://volcano.si.edu/reports_weekly.cfm |
| Volcanic islands (Japan) | Japan Coast Guard, volcano database and observation reports | https://www1.kaiho.mlit.go.jp/kaiikiDB/kaiyo30-2.htm |
| Volcanic and coastal events (USA) | USGS Volcano Hazards Program notifications | https://www.usgs.gov/programs/VHP |
| All origins, image stories | NASA Earth Observatory | https://earthobservatory.nasa.gov/ |
| Glacier-retreat islands, coastal change | Journal tables of contents: The Cryosphere, Journal of Glaciology, Geomorphology, Earth Surface Processes and Landforms, Polar Research, GEUS Bulletin, Geomorphica | journal websites (RSS) |
| All origins | Google Scholar alerts on: "new island" emerged; "newly formed island"; glacier retreat island; "lava delta"; "mud volcano" island; coseismic uplift coastline | https://scholar.google.com/scholar_alerts |

For each candidate:

1. Locate it and open the dated image series with `pipeline/ee/check_site.js` in the Earth Engine Code Editor (Landsat MSS, TM, OLI and Sentinel-2, least-cloudy scenes per period).
2. Decide: natural or not; date bracket (last image without it, first image with it); type (`island`, `attached_land`, `zone`); origin code.
3. If it qualifies, add it in a pull request: new row in `data/catalogue.csv`, new identifier at the end of `data/id_registry.txt`, `added_in` = next version, then run `python tools/validate.py` and `python tools/build.py`.
4. Close the issue with a link to the pull request, or with the reason it was not added.

## Annual release (October to December, after the August–September acquisition season)

1. Re-run the systematic detection (only the methods that passed their independent test, only on the regions where they passed) with the new final period: `pipeline/ee/run_region.js` exports the composites, `pipeline/python/analyze_region.py` builds the layers. Record the code version (git commit) in the release notes.
2. Compare with the previous release. Every new candidate island is checked on dated images before it enters the catalogue (level A). A second reader is asked whenever possible.
3. Re-check the status of existing entries for which new images exist (present, disappeared, destroyed); update `status`, `last_seen_year` and `changed_in`.
4. Update `CHANGELOG.md`, `CITATION.cff` (version, date) and `.zenodo.json`.
5. Publish a GitHub release `vX.Y`. The `release` workflow attaches the data archive; the Zenodo integration archives it and issues a version DOI under the project's concept DOI.
6. For every entry checked on dated images in this release, add its two images (before and after) to `data/confirming_images.csv` and render them with `python tools/make_chips.py`; look at each image (see `docs/README_MAP.md`).
7. Update the interactive map: set `version` in `docs/site_config.json`, run `python tools/build.py` (it rewrites `docs/catalogue.geojson` and the Earth Engine viewer `docs/ee/newland_viewer.js`), push (GitHub Pages republishes the map), then paste the new viewer into the Earth Engine app and update it. Add the new EOX Sentinel-2 cloudless year to the map when it is published. Step by step: `docs/README_MAP.md`.

## Greenland screening (method v0.7.0)

The v0.7.0 method did not meet its pre-registered recall criterion, so it is used only as a **screening list**: it produces candidates, and a candidate enters the catalogue only after a dated visual check (rules V1–V4 in `protocol/PROTOCOLE.md`), never automatically. The yearly re-run keeps the frozen code and shifts the final window by one year.

1. Before running, write a dated entry in `protocol/PROTOCOLE.md` stating the new final window (for example `F23`–`F26` instead of `F22`–`F25`), the code fingerprints and nothing else changed. A change of any rule needs a new method version and a new pre-registered test.
2. Run the tiles with `pipeline/ee/tn_v07.js` in the Earth Engine Code Editor (fine tiles `pipeline/tiles/tiles_fine.json`, large tiles `tiles_large.json`, same seeds and order). A tile that exceeds the memory of an interactive request is run as four sub-tiles (15 km cores, same 5 km margin); this is recorded in `tiles_v07.csv`.
3. Assemble with `python pipeline/python/v07_aggregate.py <batches> <out> data/catalogue.csv validation/v07/validation_set_v07.csv data/candidates_to_verify.csv` and compare the candidate list with the previous release (`island_id` is stable: the centroid to the thousandth of a degree).
4. Read every new candidate without a triage signal, and a random sample of each signalled class, on dated Landsat and Sentinel-2 series; record each reading in `validation/v07/verification_v07.csv`. Islands surrounded by sea ice need two recent scenes with open water along the whole coast.
5. Run the prior-mention search below for each confirmed island, then `python tools/add_v07_confirmed.py validation/v07/verification_v07.csv validation/v07/prior_mentions_v07.json` (it skips islands already in the catalogue) and `python tools/validate.py`.
6. Rebuild the report and the published layers: `python tools/v07_report.py <out> validation/v07/verification_v07.csv data/catalogue.csv` and `python tools/v07_export.py <out> validation/v07/verification_v07.csv pipeline/tiles/tiles_fine.json pipeline/tiles/tiles_large.json`.

## Recording a first report

An entry may be marked `first_report` or `first_scientific_report` only after a search for prior mentions, recorded in `prior_mentions_checked` with its date. The minimum search is:

1. the published inventories of new islands (Ziaja & Ostafin 2019; Ziaja & Haska 2023; Kavan et al. 2025 and its Zenodo dataset of new coastline, doi:10.5281/zenodo.14538245), by distance to the entry;
2. a literature search on the glacier, fjord or volcano name (Google Scholar or Consensus) and a web search including NASA Earth Observatory and the blog *From a Glacier's Perspective*;
3. OpenStreetMap at the position (API 0.6: `map`, then `way/<id>/history` for any coastline that encloses the point), recording whether the land is drawn as an island and since when;
4. the Greenland place-name register (Nunat Aqqi, whose names are imported into OpenStreetMap since January 2026: look for named elements within about 2 km) or the national gazetteer, whether or not the land has a name;
5. the press and science news in the language of the region (for the Russian Arctic: Northern Fleet, Russian Geographical Society, school projects such as RiskSat, government naming decrees), since several new islands were announced there and nowhere else;
6. in Antarctica, the narratives of the SCAR Composite Gazetteer searched for retreat, recession, separation, formation or disappearance of ice, not only for names.

`tools/validate.py` refuses a first report without this record or without evidence level A. When in doubt, use `first_scientific_report`, never `first_report`.

Before a first report is released, check that its point falls on the island (not in the water next to it) on the most recent clear Sentinel-2 scene, and that the island is separated by open water or sea ice on every side, not by glacier ice; a channel narrower than two pixels or in shadow does not count. A report from an outside reader that an island is missing or attached is answered by such a check, recorded in `validation/`, and, if the island fails it, by `status = retracted` (never by deleting the entry).

Plates drawn in the polar stereographic projection (EPSG:3413) have north at the top only near 45° W; at 58° E (Novaya Zemlya) north points about 100° away from the top. Write directions and distances in `image_check` or `remarks` from the coordinates (bearing computed between points), never from the orientation of a plate. Keep every CSV parseable: quote any value that holds a comma, including French decimal commas; `tools/validate.py` checks the field count of every CSV in `data/` and `validation/`.

## Scope of attached land

Land attached to older land is inventoried only when it is a new landform built above the former sea or lake level: lava deltas and flows reaching the sea, uplifted shore platforms, accreted sediment (deltas, bars, chars), mud-volcano cones, islands tied by a tombolo. Land uncovered along an existing coast by the retreat of a glacier or an ice shelf (new capes, promontories, beaches) is not inventoried, even when it is named; the new-coastline datasets cover it.

## Candidates to verify

Lands seen on images but not yet confirmed are kept in `data/candidates_to_verify.csv` with the evidence so far and the next step. They are reviewed at each annual release; a candidate becomes an entry only with dated images bracketing its appearance.

## Corrections between releases

Corrections reported with the *Correct an entry* form are handled in the next minor release (`vX.Y.z`), with the evidence quoted in the pull request and the change listed in `CHANGELOG.md`.
