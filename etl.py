import xarray as xr
import pandas as pd
import sqlite3

#transform
ds = xr.open_dataset("t2m_dec2024.nc")

ds["t2m_c"] = ds["t2m"] - 273.15



df = ds[["t2m_c"]].to_dataframe().reset_index()
df = df.rename(
    columns={
        "valid_time": "time_utc",
        "latitude": "lat",
        "longitude": "lon",
    }
)
df = df[
    (df["lat"] >= 25.8) &
    (df["lat"] <= 36.5) &
    (df["lon"] >= -106.7) &
    (df["lon"] <= -93.5)
]



#load
conn = sqlite3.connect("era5_texas.db")


df.to_sql("era5_texas_t2m", conn, if_exists="replace", index=False)

conn.close()
print("Data loaded into database")
