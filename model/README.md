# Model

- `DWF_Setup.sw`: the MIKE 21 Spectral Wave (SW) setup file. It refers to the mesh, boundary conditions, wind forcing, water level and currents in [`../input`](../input) by relative paths. Before running the model, download `AreaHD.dfsu` and `Wind.dfs2` as described in the [input README](../input/README.md).
- `DWF_Setup.log`: log file from the benchmark simulation, with the parameter settings and run time.

The benchmark simulation was run with MIKE 2027.

The simulation writes `Area.dfsu` and `Points_spectral.dfsu`. `Points.dfs0` is not written by the simulation; it is extracted from `Area.dfsu` at the observation stations. The full results are on [Zenodo](https://doi.org/10.5281/zenodo.17099653) and a one-week extract is in [`../output_sample`](../output_sample).
