# AI Declaration — NewLand

This file documents the use of AI in building the NewLand data set, its documentation and the article that describes it: which tool was used, for what, how its work was checked, and with which instructions. It is part of the archived data set.

## Tool

Claude (Anthropic), Opus 5-series models, used through the Claude app between November and December 2026, with a code-execution workspace and a browser pane on the author's computer from which Google Earth Engine (project of the author) and public web pages were used.

## What the AI did, and how it was checked

| Use | What the AI did | How it was checked |
|---|---|---|
| Code | Wrote the Earth Engine and Python code of the screening (`pipeline/`) and the data-processing, validation and figure scripts (`tools/`). | Each method version was frozen and fingerprinted before its test; the tests are in `validation/SCREENING_TESTS.md`; `tools/validate.py` checks every release. |
| Image readings | Made the first readings of dated Landsat and Sentinel-2 images (thumbnails computed in Earth Engine) and recorded the scene identifiers in `image_check`. | The author checked the Greenland first reports on ArcticDEM and Google Earth (28 November and 6 December 2026); the five islands he flagged were re-read and corrected (`validation/v012/VERIFICATIONS_2026-12-06.md`). TN-0127, TN-0147, TN-0148 and TN-0157 were checked by the author on 6 December 2026 (`validation/v012/FICHE_RELECTURE_AUTEUR.md`). |
| Check images | Found in the Landsat Collection 2 and Sentinel-2 archives the scenes used for each check and rendered the images shown on the map (`data/confirming_images.csv`, `docs/chips/`, version 0.12.1). | Scenes found by acquisition date and sensor; two discrepancies with `image_check` are recorded in the changelog. |
| Sources and prior mentions | Searched the literature, the SCAR and Norwegian Polar Institute gazetteers, OpenStreetMap, Russian sources and the web; recorded each search in `prior_mentions_checked`. | Every DOI cited was resolved and checked against its record; each entry keeps its sources and links. |
| Interactive map | Wrote the web map (`docs/index.html`) and the Earth Engine viewer (`docs/ee/`), which display the catalogue and dated satellite images. | Both are built from `data/catalogue.csv` by `tools/build.py`; tested in the author's Earth Engine project and in a headless browser; the author publishes and updates them (`docs/README_MAP.md`). |

## Prompts

The author's main instructions are summarised below. The complete conversation logs are available from the author on request.

1. Project brief (November 2026, summary): build a publishable, scientifically useful reference database of land (islands and other land) that appeared naturally since the start of the Landsat era on 23 July 1972, to be updated regularly, with an accompanying paper reporting newly validated islands; compute in Google Earth Engine; pre-register each test of the detection method before computing it; record every source and every search for prior mentions.
2. Verification request (6 December 2026, summary): re-examine five islands flagged by the author on ArcticDEM and Google Earth (TN-0089, TN-0110, TN-0111, TN-0112, TN-0113); repeat the search for prior mentions of the first reports; check that every new land and every newly revealed island reported in the literature is in the database; run four further checks (second reading of TN-0126 and TN-0127, comparison with the 35 islands of Kavan et al. 2025, official Greenland place names, a pre-submission enquiry to the journal).
3. Final round (6 December 2026, evening, summary): finish the interactive map (every new land with before/after images, dates and useful information, for researchers and the general public), explain how to put it online and update it, and mention it in the manuscript.
4. Map correction (12 December 2026, summary): show on the website and in Earth Engine the images that served directly to confirm each new land, without laying them over the map.

