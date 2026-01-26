import pandas as pd
from sqlalchemy import create_engine, false, true
from tqdm.auto import tqdm

def connect_to_data_source():
    engine = create_engine("postgresql://root:root@localhost:5432/ny_taxi")
    return engine


dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64",
    "airport_fee": "float64",
    "cbd_congestion_fee": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

df_itr = pd.read_csv(
    'yellow_tripdata_2021-01.csv',
    dtype = dtype,  # type: ignore
    parse_dates=parse_dates,
    iterator=True,
    chunksize=100000
)

firstrecord = True
for df in tqdm(df_itr):
    if firstrecord:
        df.head(n=0).to_sql(name="yellow_taxi_data", con=connect_to_data_source(), if_exists="replace")
        print("Created table in database.")
        firstrecord = False
    
    df.to_sql(name="yellow_taxi_data", con=connect_to_data_source(), if_exists="append")
    print("Completed loading CSV data to database.")