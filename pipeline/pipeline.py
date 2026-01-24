import sys
import pandas as pd

print("arguments", sys.argv)

day = int(sys.argv[1])
print(f"Running pipeline for day {day}")


df = pd.DataFrame({"day": [1, 2], "number_passenger": [3, 4]})
df['month'] = day
print(df.head())
df.to_parquet(f"output_day_{day}.parquet")