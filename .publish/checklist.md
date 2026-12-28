# Checklist for publishing on Zenodo

Work through the sections in order. The zip files are created last, from an up-to-date `main`.

## 1. Content

- `model/DWF_Setup.sw` uses relative paths, and `model/DWF_Setup.log` is from the published simulation
- `output/` contains the results of that simulation: `Area.dfsu`, `Points.dfs0`, `Points_spectral.dfsu`
- `output_sample/` is made from the same results
- Observations are dfs0 files in UTC, and each station has a row in `observations/stations.csv`
- Data sources, citations and licenses of third-party data are up to date in `README.md`

## 2. Code

- `requirements.txt` matches the packages used in the notebooks
- Notebooks in `code/` run without errors with both `output/` and `output_sample/`
- Committed notebooks were run top to bottom with the full `output/`, and `figures/` is updated
- Notebook outputs contain no local paths or warnings

## 3. Version and text

- Version number and year are updated in `README.md`, `.publish/README_input.md` and `.publish/README_output.md`
- DOI is correct in the same files and in `zenodo_text.md`
- Description, file sizes, contributors and publication date are updated in `zenodo_text.md`

## 4. Review and merge

- `/review-waterbench-case` reports no real MUST findings (zip files ignored by Git can be disregarded)
- Changes are merged into `main`
- GitHub Actions has rendered `.publish/README.pdf`. It runs when `README.md` changes on `main`, or manually from the Actions tab. The Zenodo badge must be the first line of `README.md`, as the workflow removes that line.
- The PDF looks right (figures, tables, links)

## 5. Create the zip files

Pull the latest `main` first, and delete the old zip files in `.publish/`.

- `WaterBench-MIKE21SW-SouthernNorthSea.zip`: run `python .publish/zip_repo.py` from the repository root
- `MIKE21SW-SouthernNorthSea-input.zip` and `MIKE21SW-SouthernNorthSea-output.zip`: run `zip_output_input.ipynb` from `.publish/`
- The repository zip is about 0.5 GB. If it is much larger, it contains local files such as `input_old/` or `output_old/`.
- Unzip the repository zip in an empty folder: `LICENSE` is included, and a validation notebook runs with `output_sample/`

## 6. Upload to Zenodo

- Create a new version of the [existing record](https://doi.org/10.5281/zenodo.17099653)
- Replace all files from the previous version with:
    - `README.pdf`
    - `WaterBench-MIKE21SW-SouthernNorthSea.zip`
    - `MIKE21SW-SouthernNorthSea-input.zip`
    - `MIKE21SW-SouthernNorthSea-output.zip`
- Copy title, description, contributors, funding and software link from `zenodo_text.md`
- Set version, publication date and license (CC BY-NC 4.0)
- Preview the record, then publish

## 7. After publishing

- The DOI link and badge in `README.md` lead to the new version
- The files can be downloaded, and their sizes match the local files
