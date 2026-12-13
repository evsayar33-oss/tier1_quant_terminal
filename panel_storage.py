"""Deterministic compressed panel transport; the CSV and its reader stay unchanged."""
import gzip
import hashlib
import io
import os
from pathlib import Path
import tempfile

def sha256(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
    return h.hexdigest()

def write_panel(panel, target):
    target=Path(target)
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        raw=Path(tmp)/"panel.csv"
        packed=Path(tmp)/"panel.csv.gz"
        panel.to_csv(raw,index=False)
        with raw.open("rb") as src,packed.open("wb") as file:
            with gzip.GzipFile(filename="",mode="wb",fileobj=file,compresslevel=9,mtime=0) as out:
                while block:=src.read(1024*1024):out.write(block)
        h=hashlib.sha256()
        n=0
        with gzip.open(packed,"rb") as f:
            while block:=f.read(1024*1024):
                h.update(block);n+=len(block)
        if n!=raw.stat().st_size or h.hexdigest()!=sha256(raw):
            raise ValueError("factor panel roundtrip mismatch")
        digest=sha256(packed)
        reused=target.is_file() and target.stat().st_size==packed.stat().st_size and sha256(target)==digest
        stored=packed.stat().st_size
        if not reused:os.replace(packed,target)
        result={"logical_csv_bytes":n,"compressed_bytes":stored,"sha256":digest,"unchanged_payload_reused":reused}
        print("FACTOR_PANEL_STORAGE",result)
        return result
