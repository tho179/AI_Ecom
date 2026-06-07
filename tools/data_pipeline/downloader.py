import os
import requests
from urllib.parse import urlparse


def download_url(url: str, dest_dir: str = "data") -> str:
    os.makedirs(dest_dir, exist_ok=True)
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path) or "downloaded"
    dest = os.path.join(dest_dir, filename)
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
    return dest
