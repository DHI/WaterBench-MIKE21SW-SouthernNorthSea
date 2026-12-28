from pathlib import Path
import warnings
import mikeio
import pandas as pd
import modelskill as ms

obs_fldr = Path("../observations")

def _read_obs(path):
    """Read observation dfs0 as DataFrame with column names like significant_wave_height"""
    df = mikeio.read(path).to_dataframe()
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]
    return df

def _get_point_obs(item, quantity, aux_items=None):
    """Get observations as list of PointObservation objects, for all stations where the item is measured"""
    df_stn = pd.read_csv(obs_fldr / "stations.csv", index_col="station_id", dtype={"station_id": str})
    obs = []

    for name, row in df_stn.iterrows():
        df = _read_obs(obs_fldr / f"{name}.dfs0")
        if item not in df.columns:
            continue
        o = ms.PointObservation(df, item=item, x=row['lon'], y=row['lat'], name=name, quantity=quantity, aux_items=aux_items)
        obs.append(o)

    return obs

def get_swh_point_obs():
    """Get significant wave height point observations as list of PointObservation objects"""
    q = ms.Quantity(name="Significant Wave Height", unit="meter")
    return _get_point_obs("significant_wave_height", q)

def get_tp_point_obs():
    """Get peak wave period point observations as list of PointObservation objects"""
    q = ms.Quantity(name="Peak wave period", unit="s")
    return _get_point_obs("peak_wave_period", q, aux_items="significant_wave_height")

def get_mwd_point_obs():
    """Get mean wave direction point observations as list of PointObservation objects"""
    q = ms.Quantity(name="Mean wave direction", unit="degree", is_directional=True)
    return _get_point_obs("mean_wave_direction", q)

def get_altimetry_obs():
    """Get altimetry observations as list of TrackObservation objects"""
    q = ms.Quantity(name="Significant Wave Height", unit="meter")
    altlist = []
    for path in sorted(obs_fldr.glob("Altimetry_*.dfs0")):
        mission = path.stem.split("_")[1] # get satellite name from filename
        df = _read_obs(path)

        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message=".*duplicate timestamps.*")
            # Create TrackObservation object
            o = ms.TrackObservation(df, item="significant_wave_height", x_item="longitude", y_item="latitude", name=mission, quantity=q)
        altlist.append(o)
    return altlist
