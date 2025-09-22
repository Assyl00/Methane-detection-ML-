import cdsapi
import os
import pandas as pd

# Load station data
df = pd.read_csv("/Users/assylgul/Desktop/DATASET_Dissertation25/merged_icos_noaa_gaw.csv")  # must contain: year, month
# df = df[(df.year > 2017) & (df.year < 2020)]

# Get unique (year, month) combinations
unique_times = df[['year', 'month']].drop_duplicates()

# Create output folder
os.makedirs("era5_monthly_add", exist_ok=True)

# CDS API client
# c = cdsapi.Client()
c = cdsapi.Client(
    url='https://cds.climate.copernicus.eu/api',
    key='b94f4cad-2e3f-4588-af85-0df5f1b2e90d'
)

# Variables to download
variables = [
    # '2m_temperature',
    # '10m_u_component_of_wind',
    # '10m_v_component_of_wind',
    # 'boundary_layer_height',
    'surface_solar_radiation_downwards',   # surface solar radiation (J/m²)
    'total_precipitation'                   # total precipitation (m)
]

# Download monthly files
for _, row in unique_times.iterrows():
    year = str(row['year'])
    month = f"{int(row['month']):02d}"
    out_file = f"era5_monthly_add/{year}-{month}.nc"

    if not os.path.exists(out_file):
        print(f"Downloading {year}-{month}...")
        c.retrieve(
            'reanalysis-era5-single-levels-monthly-means',
            {
                'product_type': 'monthly_averaged_reanalysis',
                'format': 'netcdf',
                'variable': variables,
                'year': year,
                'month': month,
                'time': '00:00',
                'area': [90, -180, -90, 180],  # global
            },
            out_file
        )