# Preprocessing

Notebooks used to prepare data in `input/` and `observations/` from the raw sources. The raw data is not included. This folder is part of the GitHub repository only, not the Zenodo archive.

- `preprocess_boundary_data.ipynb`: joins the 2022 and 2023 boundary files into one file per boundary, and checks the result for zero values.
- `preprocess_stations.ipynb`: converts the station data from NetCDF to CSV files.
- `stations.txt`, `output.txt`: the station names and NetCDF file names read by `preprocess_stations.ipynb`.
