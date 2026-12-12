# NewLand interactive map: how it is published and kept up to date

The map has two parts. Neither needs a server of its own, a database or a paid service.

| Part | Files | What it shows | Where it runs |
|---|---|---|---|
| **Web map** (for everyone) | `docs/index.html`, `docs/catalogue.geojson`, `docs/chips/` (images and `index.json`), `docs/site_config.json`, `docs/land.json`, `docs/vendor/leaflet-1.9.4/` | Every entry on a world map, with filters (origin, type, status, evidence, period, first reports), a search box, and an entry sheet: name, identifier, emergence interval, status, area, region, coordinates, evidence level, novelty, sources, image checks, remarks, version. **Before/after:** for the entries checked on dated images (46 in version 0.12.1), the sheet opens on the two scenes used for the check (Landsat since 1972, Sentinel-2 since 2016), side by side with a slider, same frame and same colours, with their date, sensor, the state seen and the scene identifiers; an Enlarge button shows them larger. The images are shown in the sheet, never laid over the map. English and French. Each entry has its own link (`…/#TN-0124`). | GitHub Pages (static hosting, free for a public repository) |
| **Earth Engine viewer** (zoom and other dates) | `docs/ee/newland_viewer.js` (written by `tools/build.py` from `docs/ee/viewer_template.js`, the catalogue and `data/confirming_images.csv`) | For the selected entry, two dated scenes side by side with a swipe, at full resolution. For the checked entries it opens on the very scenes used for the check; for the others, and for any years typed in, it shows the least cloudy summer scene of each year (Landsat MSS, TM, ETM+, OLI since 1972, Sentinel-2 since 2016). Link per entry: `…/view/new-land#id=TN-0124`. | Earth Engine App `new-land` of the Cloud project `cellular-arbor-456819-f9` |

The base map offers OpenStreetMap and a satellite background (EOX Sentinel-2 cloudless 2025, laid over 2021 so that the gaps of the 2025 mosaic are filled). The coastline file `land.json` is drawn only if the background tiles cannot be loaded.

## Publishing (once, about 30 minutes)

Publishing makes both parts public. It is done by the author, with his own accounts.

### 1. Earth Engine viewer

1. Open the Code Editor (https://code.earthengine.google.com) with the Google account that has the project `cellular-arbor-456819-f9`.
2. Create a new script, paste the whole content of `docs/ee/newland_viewer.js`, and click **Run**: the panel "NewLand viewer" appears with TN-0124 and its two check images (Landsat 8, 29 August 2014, and Sentinel-2, 2 August 2020). **Save** the script (for example `newland/viewer`).
3. Click **Apps**, then **New app**. Editing access: **Cloud project**, project `cellular-arbor-456819-f9`. App name: `new-land`. Source code: current contents of the editor. Click **Publish**.
4. The viewer is then at `https://cellular-arbor-456819-f9.projects.earthengine.app/view/new-land`, the address written in `docs/site_config.json` (`viewer_url`). If you choose another name, change `viewer_url`.

Earth Engine Apps are public and need no Earth Engine account to be viewed; their code is visible. Their computation counts against the project's noncommercial quota (Community tier: 150 EECU-hours a month). When the quota is used up, the apps of the project run slower until the next month; they do not stop. A daily cap can be set in the Cloud console (quota "EECU-time per day"). Changing the tier needs a billing account and is the author's decision. Do not create other projects to get more quota: Earth Engine treats this as quota farming, which its terms of service forbid.

### 2. Web map

1. Create a public GitHub repository (for example `newland`) and push the content of the archive (`newland-v0.12.1-full.zip`, unzipped, with its folders) to its `main` branch. Upload folders as folders (git, GitHub Desktop, or drag the folders onto *Add file → Upload files*): files uploaded one by one lose their folder and can overwrite each other (two `README.md`).
2. In the repository: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branch `main`, folder `/docs`, **Save**. The file `docs/.nojekyll` tells GitHub Pages to copy the files as they are.
3. After a minute or two the map is at `https://<user>.github.io/<repository>/` (for NewLand: `https://1newland.github.io/NewLand/`).
4. Fill in `docs/site_config.json`:
   - `map_url`: the address of step 3;
   - `repo_url`: `https://github.com/<user>/newland` (adds the "Report a correction" button, which opens the repository's issue forms);
   - `data_doi`: `https://doi.org/10.5281/zenodo.<number>` once the data set is deposited on Zenodo (shown in "About" as the citation).
5. Run `python3 tools/build.py`, commit and push. Then update the viewer (below), because `map_url` is written into it.

The manuscript says "online at [URL]": replace it with the address of step 3 before submission, or with the Zenodo DOI if the map is not online yet.

## Updating (each release, about 15 minutes)

1. Change the catalogue as described in `MAINTENANCE.md`. For each entry checked on dated images, add its two images to `data/confirming_images.csv` (date, sensor as in `image_check`, state seen, frame width `chip_side_km`; leave `scene_ids` and `ee_assets` empty).
2. Render the new images: `python tools/make_chips.py` (needs `pip install earthengine-api` and `earthengine authenticate` once). It finds the scenes of each date, fills in their identifiers and writes `docs/chips/<id>_<n>.jpg`. Look at each new image before publishing it.
3. Run `python tools/validate.py` and `python tools/build.py`. The build rewrites `docs/catalogue.geojson`, `data/catalogue.geojson`, `docs/chips/index.json` and `docs/ee/newland_viewer.js`.
4. Set `version` in `docs/site_config.json`, run `python tools/build.py` again, commit and push. GitHub Pages republishes the map by itself.
5. Viewer: open the saved script in the Code Editor, replace its whole content with the new `docs/ee/newland_viewer.js`, **Save**, **Run** to check (TN-0124 opens on Landsat 8, 29 August 2014, and Sentinel-2, 2 August 2020), then **Apps** → `new-land` → edit (pencil) → **Update** with the current contents.
6. Check: open the map, an entry link (`#TN-0124`), its images and the slider, the French version, and the viewer link of the same entry.

## Licences, credits and privacy

- Catalogue: CC BY 4.0 (cite the Zenodo record).
- Satellite background: Sentinel-2 cloudless 2021 and 2025 by EOX IT Services GmbH, contains modified Copernicus Sentinel data, CC BY-NC-SA 4.0 (non-commercial use only; a commercial reuse of the map would need an EOX licence). The map writes the attribution on screen.
- Check images (`docs/chips/`): Landsat images courtesy of the U.S. Geological Survey (public domain); Sentinel-2 images contain modified Copernicus Sentinel data (free and open, attribution required, shown under each image); rendered with Google Earth Engine.
- Base map: © OpenStreetMap contributors, from `tile.openstreetmap.org` under the OpenStreetMap Foundation tile usage policy (attribution shown; heavy use may be blocked). If traffic becomes heavy, for example after press coverage, replace the base layer with another OpenStreetMap-derived tile service.
- Landsat images courtesy of the U.S. Geological Survey; Sentinel-2 images from the Copernicus programme; viewer computed in Google Earth Engine.
- Leaflet 1.9.4 (BSD 2-Clause licence) is shipped in `docs/vendor/` so that the map does not depend on a code server. Coastline fallback: GSHHG (Wessel and Smith, LGPL).
- The web map sets no cookies, collects no statistics and loads no web fonts. Map images are requested from the OpenStreetMap and EOX servers, which see the visitor's IP address, as for any web map.

## Tests made on 12 December 2026 (version 0.12.1)

- Check images: the 89 images listed in `data/confirming_images.csv` were searched in the Earth Engine archive by date and sensor from the author's Code Editor; 88 were found and rendered (480 × 480 pixels, Web Mercator, same bands and stretch as the viewer) and looked at one by one. The 1972 MSS scene of TN-0013 exists (`LM01_021008_19720823`) but its archive footprint does not cover the island, so it is not shown. The 1999-07-12 scene of TN-0117 is Landsat 7 ETM+, not TM as written in `image_check`.
- Viewer: run in the Code Editor of the project with five entries (TN-0124 and TN-0108: both check images; TN-0048: two Landsat 1 MSS scenes then Landsat 5 TM; TN-0157: one check image, the other year found automatically; TN-0155: no check image, automatic search).
- Web map: headless Chrome test with stand-in background tiles and the real images: 150 entries shown by default, images and slider in the sheet (TN-0124), enlarged view, position marker on and off, French version, an entry without check images (TN-0155), an entry with one image (TN-0157), the Earth Engine window, phone layout; no script error.
- `tools/make_chips.py` reproduces the browser script in Python; it could not be run from the test machine, which has no access to Earth Engine: check its first output.

