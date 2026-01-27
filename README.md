# de-zoomcamp-2026

The python environment is in root folder of the project and not in pipeline, hence my Docker File would have some changes as compared to tutorials.

Module 1 Homework: Docker & SQL

A-1) ![Screenshot](image.png)


A-3) 
select COUNT(*) from green_taxi_trips
where trip_distance <= 1.00
and lpep_pickup_datetime between '2025-11-01' and '2025-12-01'

A-4) SELECT
    DATE(lpep_pickup_datetime) AS pickup_day,
    MAX(trip_distance) AS max_trip_distance
FROM green_taxi_trips
WHERE trip_distance < 100
GROUP BY pickup_day
ORDER BY max_trip_distance DESC
LIMIT 1;

A-5)  
select tz."Zone" from taxi_zone_lookup tz 
where tz."LocationID" = (select gtt."PULocationID" from green_taxi_trips gtt
inner join taxi_zone_lookup tz on tz."LocationID" = gtt."PULocationID"
where gtt."lpep_pickup_datetime" > '2025-11-18' and gtt."lpep_dropoff_datetime" < '2025-11-19'
group by gtt."PULocationID"
ORDER by SUM(gtt."fare_amount") desc
LIMIT 1)

A-6) select tz."Zone" from taxi_zone_lookup tz 
where tz."LocationID" = (select gtt."DOLocationID" from green_taxi_trips gtt
inner join taxi_zone_lookup tz on tz."LocationID" = gtt."PULocationID"
where tz."Zone" = 'East Harlem North'
group by gtt."DOLocationID"
ORDER by MAX(gtt."tip_amount") desc
LIMIT 1)