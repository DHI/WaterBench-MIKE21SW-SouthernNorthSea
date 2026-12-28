# Observations

Observation data for validation of the model (see the `code/model_validation_*.ipynb` notebooks). All timestamps are in UTC.

- `measurements/`: one CSV file per station, named `<station>.csv`, with the wave parameters measured at the station.
- `altimetry/`: one CSV file per satellite, named `altimetry_<satellite>.csv` (`3a`, `3b`, `6a`, `c2`, `j3`, `sa`), with the position and significant wave height along the satellite tracks.
- `stations.csv`: station names and coordinates (longitude and latitude in degrees).
- `stations_swh.csv`, `stations_pwp.csv`, `stations_mwd.csv`: the stations used for validation of significant wave height, peak wave period and mean wave direction.

The data sources and processing steps are described in the main [README](../README.md).
