# Preprocessing

Notebooks used to prepare data in `input/` and `observations/` from the raw sources. The raw data (NetCDF files and original boundary files) is not included. This folder is part of the GitHub repository only, not the Zenodo archive.

- `preprocess_boundary_data.ipynb`: joins the 2022 and 2023 boundary files into one file per boundary, and checks the result for zero values.
- `preprocess_stations.ipynb`: converts the station data from NetCDF to CSV files in `observations_csv/measurements/`.
- `clean_station_data.ipynb`: removes a malfunction period and outliers from the CSV files of three stations. Run it after `preprocess_stations.ipynb`. The CSV files in the repository are already cleaned.
- `download_altimetry_data.ipynb`: downloads the altimetry data and saves it as CSV files in `observations_csv/altimetry/`. It requires an API key from DHI, which must not be written in the notebook. Running it overwrites the CSV files in the repository.
- `convert_observations_to_dfs0.ipynb`: converts the station and altimetry CSV files in `observations_csv/` to the dfs0 files in `observations/`.
- `observations_csv/`: the station (`measurements/`) and altimetry (`altimetry/`) observations as CSV files, read by `convert_observations_to_dfs0.ipynb`.
- `stations.txt`, `output.txt`: the station names and NetCDF file names read by `preprocess_stations.ipynb`.
