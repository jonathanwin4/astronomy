"""Offline verification of the archived search fields and their control counts."""
import csv, gzip, hashlib, json, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parent
fields = list(csv.DictReader((root/'expanded-fields.csv').open()))
assert len(fields) == 24
assert sum(int(r['stars']) for r in fields) == 1027381
for row in fields:
    name = row['field']
    path = root/'cache'/(name+'.csv')
    data = gzip.decompress(path.with_suffix('.csv.gz').read_bytes())
    receipt = json.loads((root/(name+'.json')).read_text())
    assert hashlib.sha256(data).hexdigest() == receipt['sha256'], name
    if not path.exists():
        path.write_bytes(data)
    elif path.read_bytes() != data:
        raise ValueError(f'Different file already present at {path}')
for script in (['pd4step2.py'] if '--full' in sys.argv else []) + ['pd4step2check.py']:
    subprocess.run([sys.executable, script], cwd=root, check=True)
