import gzip
import json
import pandas as pd
from typing import Union


def read_file(path: str) -> pd.DataFrame:
    if path.endswith(".csv") or path.endswith(".tsv"):
        sep = "," if path.endswith(".csv") else "\t"
        return pd.read_csv(path, sep=sep, low_memory=False)
    if path.endswith(".jsonl") or path.endswith("jsonl.gz"):
        open_fn = gzip.open if path.endswith(".gz") else open
        rows = []
        with open_fn(path, "rt", encoding="utf-8") as f:
            for line in f:
                rows.append(json.loads(line))
        return pd.DataFrame(rows)
    if path.endswith(".json"):
        with open(path, "rt", encoding="utf-8") as f:
            data = json.load(f)
        # if list of objects
        if isinstance(data, list):
            return pd.DataFrame(data)
        # if dict of lists or records
        return pd.json_normalize(data)
    # try gzip CSV
    if path.endswith(".gz"):
        try:
            return pd.read_csv(path, compression='gzip', low_memory=False)
        except Exception:
            pass
    raise ValueError(f"Unsupported file format: {path}")
