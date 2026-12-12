# NewLand: a curated data set of new land since 1972, with first reports of 17 islands in Greenland

DATA ARTICLE | SHORT — GEUS Bulletin 

Clément Attali¹* (ORCID 0009-0008-8104-2275)
¹ Independent researcher, Rennes, France
\* Corresponding author: [clement.attali@orange.fr]
Keywords: coastal change, glacier retreat, Landsat, Sentinel-2, volcanic islands

## Abstract

Islands and other land keep appearing as glaciers retreat, volcanoes erupt and coasts rise, but no open data set lists them across origins since satellite observation began. As their number is expected to increase with climate change, they need to be tracked globally. NewLand 0.12.0 is a curated data set of land that emerged naturally after Landsat 1 began observing on 23 July 1972. It holds 156 current entries (135 islands, 11 new lands attached to older land and 10 diffuse zones) and six retracted entries. Glacier retreat accounts for 102 entries and volcanism for 33; 64 entries are in Greenland. Each entry has a persistent identifier, coordinates, genesis, an emergence interval, a status, its sources and an evidence level. Entries come from published inventories, naming authorities, agency reports and a Landsat and Sentinel-2 screening whose candidates were checked on dated images. The data set reports 17 islands in front of Greenland glaciers for the first time in the scientific literature (0.05–7.7 km², separated between 1988 and 2020). It can serve to update charts, maps and place-name registers, to study glacier, volcanic and coastal change, and as a reference list for new land. Updates are planned every year.

## Tabular abstract

| Field | Content |
|---|---|
| Geographical coverage | Global: Greenland (64 entries), Russian Arctic, Svalbard, Iceland, Alaska, Arctic Canada, Antarctica and volcanic or tectonic coasts elsewhere. One point per entry (WGS 84); outlines for 16 first reports. |
| Temporal coverage | 23 July 1972 to November 2026. Emergence dated to an interval between two images (years). |
| Subject(s) | Cryosphere, Geomorphology, Computational geoscience, informatics and remote sensing |
| Data format(s) | Compiled and analysed data: CSV, GeoJSON and GeoPackage (WGS 84); JSON schema; documentation in Markdown. |
| Sample collection & analysis | Literature and naming-register searches; Landsat and Sentinel-2 screening in Google Earth Engine; visual checks of dated images; searches for prior mentions. |
| Parameters | Identifier, name, coordinates, genesis, entity type, emergence interval, status, area, evidence level, sources, novelty and prior-mention search. |
| Related publications | Kavan et al. 2025, https://doi.org/10.1038/s41558-025-02282-5; Ziaja & Haska 2023, https://doi.org/10.1002/ldr.4583 |
| Potential application(s) | Updating charts, maps and place-name registers; studies of glacier, volcanic and coastal change; a reference list for announcements of new land. |

## Introduction

Retreating marine-terminating glaciers have uncovered new coasts, straits and islands across the Arctic (Ziaja & Ostafin 2019; Ziaja & Haska 2023). Kavan et al. (2025) mapped the new coasts of Northern Hemisphere marine-terminating glaciers for 2000–2020 and counted 35 new islands larger than 0.5 km². Volcanic islands grow and erode within decades (Plank et al. 2026), and coral islands change shape with sediment supply (Kench et al. 2018). Each inventory covers one origin, one region or one size class, and many new islands are first noticed outside the scientific literature, by naming authorities, navies or the press, in records that are hard to find and rarely dated.

NewLand gathers these records in one open data set of land that emerged naturally since 1972, states for each entry what is known and how, and adds new islands checked on dated satellite images, 17 of them in Greenland reported here for the first time in the scientific literature.

## Data collection

### Definitions

An *island* is land entirely surrounded by water at the latest observation. *Attached land* is new land contiguous with older land and built above the former sea or lake level, such as a lava delta or a former island joined by a tombolo; land uncovered along an existing coast by glacier or ice-shelf retreat is left to new-coastline data sets (Kavan et al. 2025). A *zone* is a diffuse gain without a mapped outline, such as an uplifted coast. The minimum unit for land found by this work is 0.05 km²; published islands are kept whatever their size.

Eleven genesis codes describe the origin: G1–G5 for glacier retreat (marine-, lake- and land-terminating glaciers, emerging nunataks, ice-shelf break-up), V for volcanism, S for sedimentation, L for the fall of a lake or closed-sea level, T for coseismic uplift, I for isostatic uplift and M for mud volcanoes. Emergence is an interval, from the last image showing the land attached or submerged to the first showing it separated or emerged. Evidence is level A when this work checked the entry on dated images from two dates or sensors, B for a peer-reviewed source and C for a naming authority, an agency or the press. An entry is *known* when its emergence was already described, and a *first scientific report* when the land appears on maps or in data sets but its emergence was never described in a peer-reviewed source.

### Sources

Known entries come from a logged literature search (new Arctic islands, volcanic islands, uplift and sedimentation studies), from the Composite Gazetteer of Antarctica of the Scientific Committee on Antarctic Research (SCAR 2026), the place-name register of the Norwegian Polar Institute (Norwegian Polar Institute 2026) and naming decrees of the Russian government. Gazetteer entries were kept only when the naming authority describes the emergence and dates it; 21 entries enter in this way at level C. Agency and press announcements enter at level C when they give a position and a date, and are checked on images where possible.

### Satellite screening

Candidates were sought with an algorithm run in Google Earth Engine (Gorelick et al. 2017). It compares water, land and ice in Landsat 5 TM composites of 1984–1990 with Landsat 8 OLI and Sentinel-2 composites of 2022–2025 and classes each island as born, revealed, pre-existing or uncertain. It covered the ice–ocean margin of Greenland, taken from the masks of the Greenland Ice Mapping Project (Howat et al. 2014), 215 zones elsewhere in the Arctic and test cells in Antarctica and Svalbard. Six tests against islands published independently of this work, each fixed before computation, showed that the screening finds candidates but cannot count new land: it recovered 27–69 % of the reference islands in the three recall tests with at least 11 of them, and 7–15 % of its candidates were new islands (`validation/SCREENING_TESTS.md`). It is therefore used only as a source of candidates.

### Visual checks and dating

No candidate enters the data set without a check on dated images. Each candidate was followed through the Landsat and Sentinel-2 archive to find the last image with the land attached or submerged and the first with open water all around; the scene identifiers are stored with each entry. In Greenland, 201 of the 216 candidates without a warning flag were read: 30 were confirmed as islands (15 %; Wilson 95 % interval 11–21 %), 15 of them absent from published inventories. The author then checked the first reports and the level-A entries added in version 0.12.0 on Sentinel-2 images, the ArcticDEM mosaic (Porter et al. 2023) and Google Earth; the five islands he flagged were re-examined on Sentinel-2 and Landsat.

### Search for prior mentions

For each confirmed island, the search covered published inventories, the 2000–2020 new-coastline data set of Kavan & Szczypińska (2024), the OpenStreetMap edit history, the official Greenland place-name register (Nunat Aqqi, as imported into OpenStreetMap in January 2026), glacier blogs, naming registers, and literature and web searches by glacier and place name, including Russian sources for the Russian Arctic. The date and result of each search are stored with the entry. Two islands of the Greenland screening and four of the Arctic screening proved to have been described in grey literature or announcements; they are recorded as known, with this work's dating.

### Use of AI tools

The code, the first image readings and the searches for sources were produced with an AI assistant (Claude, Anthropic) under the author's direction, as detailed in the AI Declaration and in `AI_DECLARATION.md`, which lists the prompts. Each image reading is recorded with its scene identifiers so that it can be repeated, and the first reports were checked by the author.

## Data processing and quality control

Each record has 30 fields, described in `DATA_DICTIONARY.md`. A JSON schema, a Frictionless data package and a validator script (`tools/validate.py`) check types, codes and consistency rules: for example, a first report must have evidence level A and a recorded search, identifiers are never reused, and every CSV file keeps one field count per row. Areas of the first reports are those of outlines drawn on Sentinel-2; other areas are taken from the sources. Statistics and figures exclude retracted entries.

## Data description and main features

### The catalogue

NewLand 0.12.0 holds 162 entries, of which 156 are current (Fig. 1): 135 islands, 11 attached lands and 10 zones. Glacier retreat explains 102 entries, ice-shelf break-up 4, volcanism 33, coseismic or isostatic uplift 8, sedimentation 4, mud volcanoes 4 and lake recession 1. Greenland holds 64 entries, Antarctica 18, the Russian Arctic 14, Svalbard 7, Alaska 3, Iceland 2 and Arctic Canada 1; of the other 47, about half lie on the island arcs of the western Pacific and Indonesia. In all, 150 entries emerged after 23 July 1972; six whose emergence may predate that date are kept and flagged.

Evidence is level A for 47 entries, B for 83 and C for 26. At the latest observation, 131 entries are present, 21 have disappeared (18 volcanic and 3 mud-volcano islands), one was destroyed, one is still forming and the fate of two islets born at Anak Krakatau in September 2026 is unknown. Island areas range from 0.02 to 2598 km² (median 1.4 km², 91 islands with a known area); 29 islands are smaller than 0.5 km², the lower limit of the largest Arctic inventory. Sixty-three entries have their latest possible year of emergence in 2010–2019, against 20 in 1972–1989 (Fig. 2). Six retracted entries keep their identifiers and the reason: TN-0110 (below) and five islets north of Greenland, announced between 1978 and 2021 as the northernmost land on Earth, which proved to be grounded icebergs (Nissen et al. 2025).

![Fig. 1](fig1_map.png)

**Fig. 1.** Location of the 156 current entries of NewLand 0.12.0 by genesis (**a**) and of the 64 entries in Greenland, 47 published and 17 first reported (**b**). Open circles: islands first reported in this data set; blue dots in **b**: published entries. Projections: Robinson (**a**), polar stereographic (**b**). Retracted entries are not shown. Data: `data/catalogue.csv`.

![Fig. 2](fig2_timing.png)

**Fig. 2.** Entries by five-year period of their latest possible year of emergence, by genesis (151 current entries whose latest possible year is 1972 or later: the upper bound of the emergence interval, or its lower bound when no upper bound is known). Data: `data/catalogue.csv`.

### First reports

Seventeen islands in Greenland are reported here for the first time in the scientific literature (Table 1). They lie in front of tidewater glaciers in the north-west and west (De Dødes Fjord, Qimusseriarsuaq (Melville Bay), Kangerlussuaq (Gieseckes Isfjord) and Ikeq (Upernavik Isfjord)), in the south and south-east, on the east coast and in the north-east (Zachariae Isstrøm). Four exceed 0.5 km²; the largest, TN-0124 (7.7 km²), was freed from the floating tongue of Zachariae Isstrøm between 2014 and 2020. Most have a coastline in OpenStreetMap or in the new-coastline data set of Kavan & Szczypińska (2024), but neither their emergence nor its date had been described. None carries an authorised name, and none is among the 35 new islands of Kavan et al. (2025), all of which are in NewLand. Four come from the development of the screening and 13 from the screening of the Greenland margin.

The author's check flagged five islands of the previous version. TN-0111 and TN-0113 were confirmed (the channel of TN-0113, 200–400 m wide, lies in shadow on Google Earth), TN-0089 was confirmed at corrected coordinates, the separation of TN-0112 was re-dated from 1992–2000 to 2002–2013, and TN-0110 proved continuous with the shore and was retracted (`validation/v012/VERIFICATIONS_2026-12-06.md`).

One islet outside Greenland has no prior mention so far: TN-0127 (0.07 km²), at the head of Barry Arm, Alaska, confirmed by the author's second reading. TN-0126, a first report in version 0.11.1, lies at the front of Vilkitsky South Glacier in Novaya Zemlya. Russian sources showed that a school satellite project had announced it in January 2018; a second islet that the same group reported in July 2020 was added as TN-0147. Both are recorded as known.

**Table 1.** Islands first reported in NewLand 0.12.0. Separation: last image with the land attached or under ice, and first image with open water all around. Data: `data/first_reports_v0.12.0.csv`, `data/first_reports_outlines_v0.12.0.geojson`.

| ID | Location | Lat, lon (°) | Area (km²) | Separation |
|---|---|---|---|---|
| TN-0089 | Qimusseriarsuaq (Melville Bay), Hayes Gletscher | 74.726, −56.537 | 0.08 | 2012–2014 |
| TN-0107 | Ikeq (Upernavik Isfjord) | 72.794, −54.495 | 3.6 | 1997–2003 |
| TN-0108 | Ikeq (Upernavik Isfjord) | 72.775, −54.452 | 2.8 | 1988–1997 |
| TN-0109 | Ikeq (Upernavik Isfjord) | 72.791, −54.425 | 0.05 | 1997–2000 |
| TN-0111 | Søren Norby Islands, SE Greenland | 64.465, −40.446 | 0.09 | 2004–2017 |
| TN-0112 | Qimusseriarsuaq, Hayes Gletscher | 74.817, −56.635 | 0.09 | 2002–2013 |
| TN-0113 | Kangerlussuaq (Gieseckes Isfjord), NW Greenland | 73.519, −55.500 | 3.44 | 1996–2004 |
| TN-0114 | Nordre Parallelgletsjer, E Greenland | 67.816, −32.557 | 0.10 | 2000–2016 |
| TN-0116 | Isortoq, SE Greenland | 61.440, −42.578 | 0.09 | 2001–2015 |
| TN-0117 | Isortoq, SE Greenland | 61.446, −42.577 | 0.10 | 1999–2019 |
| TN-0118 | De Dødes Fjord, NW Greenland | 76.217, −66.626 | 0.14 | 2013–2019 |
| TN-0120 | Qalerallit Imaat, S Greenland | 61.034, −46.749 | 0.08 | 2014–2019 |
| TN-0121 | Zachariae Isstrøm front, NE Greenland | 79.104, −19.193 | 0.19 | 2000–2019 |
| TN-0122 | Zachariae Isstrøm front | 79.109, −19.202 | 0.17 | 2014–2019 |
| TN-0123 | Achton Friis Islands, NE Greenland | 78.990, −19.193 | 0.05 | 2014–2019 |
| TN-0124 | Zachariae Isstrøm, former floating tongue | 78.732, −20.781 | 7.75 | 2014–2020 |
| TN-0125 | De Dødes Fjord, NW Greenland | 76.250, −66.820 | 0.21 | 2013–2020 |
| TN-0127 | Barry Arm, Alaska | 61.120, −148.157 | 0.07 | 2003–2017 |

### Files

The data set (Attali 2026) is distributed as `data/catalogue.csv` (UTF-8), `data/catalogue.geojson` and `data/catalogue.gpkg` (WGS 84). The first reports are listed in `data/first_reports_v0.12.0.csv`, with their outlines in `data/first_reports_outlines_v0.12.0.geojson`. `data/candidates_to_verify.csv` lists 32 candidate records not yet checked, and `data/id_registry.txt` every identifier issued. The schema, data dictionary, changelog, maintenance guide, validation journals and code (`pipeline/`, `tools/`) are included, with a README describing every file. An interactive map, updated with each release, shows every entry with its dates, evidence and sources, and opens dated before-and-after satellite images, from Sentinel-2 mosaics since 2016 and, through an Earth Engine viewer, from the Landsat archive since 1972 (`docs/index.html` and `docs/ee/newland_viewer.js`, online at [URL]).

### Limitations and updates

NewLand is curated, not exhaustive, and makes no completeness claim. Greenland is well covered; the Russian and Canadian Arctic and Antarctica less so. One candidate record groups about forty islands announced by the Northern Fleet without coordinates, and seven islands listed on a glacier blog are not yet located; grey literature in languages other than English remains the main gap. Source coordinates are centroids, and published emergence dates are kept as given unless images contradict them. The image readings were not blind: the author's checks are second readings made with knowledge of the first. A new release is planned each year after the Arctic summer: candidates are checked, statuses re-examined and every change recorded in the changelog. Identifiers are never reused, and users can report missing or wrong entries through the repository.

## Acknowledgements

Landsat data courtesy of the U.S. Geological Survey; Sentinel-2 data from the Copernicus programme of the European Union; processing in Google Earth Engine. DEMs provided by the Byrd Polar and Climate Research Center and the Polar Geospatial Center under NSF-OPP awards 1043681, 1542736, 1543501, 1559691, 1810976 and 2129685. Place names from the SCAR Composite Gazetteer of Antarctica, the Norwegian Polar Institute and Nunat Aqqi; map data © OpenStreetMap contributors.

## Additional information

**Funding statement.** This work received no specific funding.

**Author contributions.** CA: conceptualisation, methodology, validation, data curation, writing – review and editing.

**Competing interests.** The author declares no competing interests.

**Additional files.** NewLand 0.12.0 is archived on Zenodo: (https://doi.org/10.5281/zenodo.25008431), with a README describing every file. The data are released under a CC BY 4.0 licence and the code under the MIT licence. A copy is supplied to the reviewers with the submission.

## AI Declaration

Claude (Anthropic; Opus 5-series models in the Claude app, November–December 2026) was used under the author's direction to write the Earth Engine and Python code of the screening, the data processing and the interactive map, to make the first readings of dated images and to search the literature, gazetteers and the web for sources and prior mentions. The author checked the first reports on independent imagery, made the corrections of version 0.12.0, revised the text and takes full responsibility for the content. The main prompts are listed in `AI_DECLARATION.md` in the data set.

## References

Attali, C. 2026: NewLand: a curated data set of new land since 1972, version 0.12.0 [data set]. Zenodo. https://doi.org/10.5281/zenodo.25008431

Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D. & Moore, R. 2017: Google Earth Engine: planetary-scale geospatial analysis for everyone. Remote Sensing of Environment 202, 18–27. https://doi.org/10.1016/j.rse.2017.06.031

Howat, I.M., Negrete, A. & Smith, B.E. 2014: The Greenland Ice Mapping Project (GIMP) land classification and surface elevation data sets. The Cryosphere 8, 1509–1518. https://doi.org/10.5194/tc-8-1509-2014

Kavan, J. & Szczypińska, M. 2024: New and lost coast due to retreat/advance of Northern Hemisphere marine-terminating glaciers in the 21st century [data set]. Zenodo. https://doi.org/10.5281/zenodo.14538245

Kavan, J., Szczypińska, M., Kochtitzky, W., Farquharson, L., Bendixen, M. & Strzelecki, M.C. 2025: New coasts emerging from the retreat of Northern Hemisphere marine-terminating glaciers in the twenty-first century. Nature Climate Change 15, 528–537. https://doi.org/10.1038/s41558-025-02282-5

Kench, P.S., Ford, M.R. & Owen, S.D. 2018: Patterns of island change and persistence offer alternate adaptation pathways for atoll nations. Nature Communications 9, 605. https://doi.org/10.1038/s41467-018-02954-1

Nissen, M., Forsberg, R. & Rasch, M. 2025: Northernmost land in the world re-confirmed: islands north of Greenland are icebergs. Polar Record 61, e14. https://doi.org/10.1017/S0032247425000051

Norwegian Polar Institute 2026: Place names in Norwegian polar areas (API). https://next.api.npolar.no/placename/ (accessed November 2026)

Plank, S. et al. 2026: Growth and erosion of volcanic islands since 1963 analyzed by multi-sensor satellite data and historical records. Bulletin of Volcanology 88, 66. https://doi.org/10.1007/s00445-026-01987-5

Porter, C. et al. 2023: ArcticDEM – Mosaics, version 4.1 [data set]. Harvard Dataverse. https://doi.org/10.7910/DVN/3VDC4W

SCAR 2026: Composite Gazetteer of Antarctica. Scientific Committee on Antarctic Research. https://placenames.aq (accessed November–December 2026)

Ziaja, W. & Haska, W. 2023: The newest Arctic islands and straits: origin and distribution, 1997–2021. Land Degradation & Development 34, 1984–1990. https://doi.org/10.1002/ldr.4583

Ziaja, W. & Ostafin, K. 2019: Origin and location of new Arctic islands and straits due to glacial recession. Ambio 48, 25–34. https://doi.org/10.1007/s13280-018-1041-z
