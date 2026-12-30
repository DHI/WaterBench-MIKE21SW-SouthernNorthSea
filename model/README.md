# Model

- `DWF_Setup.sw`: the MIKE 21 Spectral Wave (SW) setup file. It refers to the mesh, boundary conditions, wind forcing, water level and currents in [`../input`](../input) by relative paths. Before running the model, download `AreaHD.dfsu` and `Wind.dfs2` as described in the [input README](../input/README.md).
- `DWF_Setup.log`: log file from the benchmark simulation, with the parameter settings and run time.
- `Points_extraction.dxfm`: setup file for the MIKE Zero Data Extraction FM tool, which extracts `Points.dfs0` from `Area.dfsu`. See [below](#extracting-pointsdfs0).

The benchmark simulation was run with MIKE 2027.

The simulation writes `Area.dfsu` and `Points_spectral.dfsu`. `Points.dfs0` is not written by the simulation; it is extracted from `Area.dfsu` at the observation stations, as described below. The full results are on [Zenodo](https://doi.org/10.5281/zenodo.17099653) and a one-week extract is in [`../output_sample`](../output_sample).

## Extracting Points.dfs0

The notebooks `code/model_validation_wave_*.ipynb` read the model results at the observation stations from `output/Points.dfs0`. The output on Zenodo already includes this file. To validate your own simulation, create it as follows:

1. Place `Area.dfsu` from your simulation in the `output/` folder in the root of the repository.
2. Open `Points_extraction.dxfm` in MIKE Zero (Data Extraction FM). The stations are already defined. If your simulation has a different number of time steps than the benchmark simulation, adjust the last time step (35038 in the file).
3. Run the extraction. The result is written to `Points_extraction.dxfm - Result Files/Points.dfs0`, next to the setup file.
4. Copy `Points.dfs0` to `output/`.
