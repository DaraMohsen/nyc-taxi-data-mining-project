# Data provenance
- NYC Open Data, 2024 Yellow Taxi Trip Data: https://data.cityofnewyork.us/Transportation/2024-Yellow-Taxi-Trip-Data/rwwi-khbc
- NYC Taxi & Limousine Commission, official monthly trip records and taxi zone lookup: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- Monthly source files: https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet ; same naming for 2024-02 and 2024-03.
- Zone lookup: https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv

The downloader records SHA-256 hashes, source row counts and sample seeds in source_manifest.json. Sampling is uniform without replacement within each monthly file (20,000 each, seeds 42, 43, 44). This is a balanced monthly sample, not a census or population-weighted sample. TLC publishes vendor-submitted records and does not warrant accuracy. The original monthly files remain in the ignored monthly_cache folder; the sampled CSV is the reproducible project input. The project archive initially contains no trip records; download is required. No synthetic trip data is part of the submission.
