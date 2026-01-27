from logging import root
import pandas as pd
from sqlalchemy import create_engine, false, true
from tqdm.auto import tqdm
import click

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
def connect_to_data_source(pg_user, pg_password, pg_host, pg_port):
    engine = create_engine(f"postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/ny_taxi")
    return engine

@click.command()
@click.option('--data-source', default='yellow_tripdata_2021-01.csv', help='Path to CSV file')
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--target-table', default='yellow_taxi_data', help='Target table name')
@click.option('--chunk-size', default=100000, type=int, help='Chunk size for reading CSV')

def run(data_source, pg_user, pg_pass, pg_host, pg_port, target_table, chunk_size):
    
    engine = connect_to_data_source(pg_user, pg_pass, pg_host, pg_port)
    
    click.echo(f"Reading CSV file: {data_source}")
    df_itr = pd.read_csv(
        data_source,
        dtype=dtype,  # type: ignore
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunk_size
    )

    firstrecord = True
    for df in tqdm(df_itr):
        if firstrecord:
            df.head(n=0).to_sql(
                name=target_table, 
                con=engine, 
                if_exists="replace")
            click.echo(f"Created table '{target_table}' in database.")
            firstrecord = False

        df.to_sql(name=target_table,
                con=engine,
                if_exists="append")
    
    click.echo("Completed loading CSV data to database.")

if __name__ == "__main__":
    run()