# Input

Input data for the MIKE 21 SW model setup in [`../model`](../model):

- `Mesh_8000_elems.mesh`: flexible mesh (about 8,000 triangular elements) with bathymetry interpolated to the mesh nodes.
- `SW_North_BC.dfs2`, `SW_NorthEast_BC.dfs2`, `SW_NorthWest_BC.dfs2`, `SW_South_BC.dfs2`: spectral wave energy density on the open boundaries (36 frequencies x 36 directions).
- `AreaHD.dfsu`: water level and current velocities in the full domain, from the MIKE 21 HD model of the same area.
- `Wind.dfs2`: wind velocities and air pressure (air pressure is not used by the SW model).

`AreaHD.dfsu` and `Wind.dfs2` are too large for GitHub and are not stored in this repository. Download `MIKE21SW-SouthernNorthSea-input.zip` from [Zenodo](https://doi.org/10.5281/zenodo.17099653) and copy the two files to this folder before running the model.
