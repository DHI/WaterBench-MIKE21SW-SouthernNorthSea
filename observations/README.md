# Observations

Observation data for validation of the model (see the `code/model_validation_*.ipynb` notebooks). All timestamps are in UTC.

- `<station_id>.dfs0`: one file per station, with the wave parameters measured at the station.
- `Altimetry_<mission>.dfs0`: one file per satellite (`3a`, `3b`, `6a`, `c2`, `j3`, `sa`), with the position and significant wave height along the satellite tracks.
- `stations.csv`: station IDs, coordinates (longitude and latitude in degrees) and coordinate reference system. `station_id` matches the name of the dfs0 file.

The dfs0 files contain the following items:

| Item | Unit | CF standard name | Available in |
| --- | --- | --- | --- |
| Significant wave height | m | `sea_surface_wave_significant_height` | All files |
| Peak wave period | s | `sea_surface_wave_period_at_variance_spectral_density_maximum` | All stations |
| Mean wave direction | degree | `sea_surface_wave_from_direction` | `Europlatform2`, `IJmuidenMunitiestort`, `WaddenEierlandseGat` |
| Longitude, Latitude | degree | `longitude`, `latitude` | Altimetry files |

`Europlatform2` combines two stations at the same location: significant wave height and peak wave period are from Europlatform2, and mean wave direction (November to December 2023) is from Europlatform3.

The data sources and processing steps are described in the main [README](../README.md).
