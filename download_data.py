"""Download genuine TLC records and make a reproducible 60,000-row sample.
Run from project directory: python download_data.py
The full monthly files are cached locally; only the sample is needed for notebooks.
"""
from pathlib import Path
import hashlib, json
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
CACHE = DATA / 'monthly_cache'
BASE = 'https://d37ci6vzurychx.cloudfront.net'
MONTHS = ['2024-01', '2024-02', '2024-03']
COLUMNS = ['tpep_pickup_datetime','tpep_dropoff_datetime','PULocationID','DOLocationID',
           'passenger_count','trip_distance','fare_amount','VendorID']
SAMPLE_PER_MONTH = 20000

def download(url, path):
    if path.is_file() and path.stat().st_size > 0:
        print('Using local file:', path.name, flush=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.part')
    print('Downloading', url, flush=True)
    with requests.get(url, stream=True, timeout=(30,120)) as response:
        response.raise_for_status()
        with tmp.open('wb') as f:
            for block in response.iter_content(chunk_size=1024*1024):
                if block: f.write(block)
    tmp.replace(path)

def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def main():
    DATA.mkdir(exist_ok=True)
    parts, sources = [], []
    for i, month in enumerate(MONTHS):
        filename = f'yellow_tripdata_{month}.parquet'
        path = CACHE / filename
        url = f'{BASE}/trip-data/{filename}'
        download(url, path)
        frame = pd.read_parquet(path, columns=COLUMNS)
        if len(frame) < SAMPLE_PER_MONTH: raise ValueError(f'Unexpectedly small file: {path}')
        sample = frame.sample(n=SAMPLE_PER_MONTH, random_state=42+i).copy()
        sample['source_month'] = month
        parts.append(sample)
        sources.append(dict(month=month,url=url,source_rows=len(frame),sample_rows=len(sample),seed=42+i,sha256=sha256(path)))
        print(f'{month}: {len(frame):,} original rows; {len(sample):,} sampled', flush=True)
    zones = DATA/'taxi_zone_lookup.csv'
    download(f'{BASE}/misc/taxi_zone_lookup.csv',zones)
    z = pd.read_csv(zones)
    if not {'LocationID','Borough','Zone'}.issubset(z.columns): raise ValueError('Unexpected zone lookup schema')
    out = DATA/'taxi_trips_sample.csv'
    pd.concat(parts, ignore_index=True).to_csv(out,index=False)
    manifest = {'sampling':'Uniform without replacement within each source month; before cleaning. Equal monthly sample sizes, not population weights.', 'sources':sources,'sample_sha256':sha256(out),'zone_lookup_sha256':sha256(zones),'zone_lookup_url':f'{BASE}/misc/taxi_zone_lookup.csv'}
    (DATA/'source_manifest.json').write_text(json.dumps(manifest, indent=2),encoding='utf-8')
    print(f'Saved {out} and source_manifest.json. Ready to run both notebooks.')

if __name__ == '__main__':
    main()
