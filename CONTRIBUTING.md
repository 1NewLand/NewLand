# Contributing

Corrections and new entries are welcome from anyone.

## Report without editing files

Open an issue with one of the two forms:

- **Report new land**: location, origin, dates and evidence (publication, agency report, or dated satellite images with their dates);
- **Correct an entry**: identifier (`TN-xxxx`), what is wrong, and the evidence.

The maintainer checks the evidence on dated images (`MAINTENANCE.md`) and answers in the issue.

## Edit the catalogue yourself

1. Fork the repository and create a branch.
2. Edit `data/catalogue.csv` (UTF-8, comma-separated; field definitions in `DATA_DICTIONARY.md` and `schema/catalogue.schema.json`).
   - New entry: take the next free identifier, append it to `data/id_registry.txt`, set `added_in` to the next version.
   - Correction: change the fields and set `changed_in`.
   - False entry: set `status` to `retracted` and give the reason in `remarks`. Do not delete the row.
3. Run the checks (Python 3, no extra package needed):

   ```
   python tools/validate.py
   python tools/build.py
   ```

4. Open a pull request using the template, with the evidence for each entry. The `validate` check must pass.

## What qualifies

Natural land that appeared after 23 July 1972 (start of Landsat 1): an island, land attached to existing land, or a zone of diffuse gain (uplifted coast, delta, atoll group), that can be located and dated to the year or to an interval. Reclaimed land and artificial islands are out of scope.

## Credit

Contributors are listed in `CHANGELOG.md` for the release that includes their contribution, and in `CITATION.cff` when their contribution is substantial.
