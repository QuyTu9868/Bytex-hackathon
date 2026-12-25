"""Downloads Binance spot BTCUSDT 1h candles, checks them against SHA256SUMS and writes one CSV.

Run from the repository root. Uses only the Python standard library.
"""
import hashlib
import io
import pathlib
import urllib.request
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "data" / "raw"
CSV = HERE / "data" / "btcusdt-1h.csv"
BASE = "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1h/"
HOUR_MS = 3_600_000

RAW.mkdir(parents=True, exist_ok=True)
rows = ["timestamp,open,high,low,close,volume"]
for line in (HERE / "SHA256SUMS").read_text().splitlines():
    expected, name = line.split()
    path = RAW / name
    if not path.exists():
        with urllib.request.urlopen(BASE + name, timeout=60) as response:
            path.write_bytes(response.read())
    blob = path.read_bytes()
    actual = hashlib.sha256(blob).hexdigest()
    if actual != expected:
        raise SystemExit(f"checksum mismatch for {name}: {actual}")
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        for kline in archive.read(archive.namelist()[0]).decode().splitlines():
            if not kline[0].isdigit():
                continue
            fields = kline.split(",")
            open_time = int(fields[0])
            # Binance switched these files from milliseconds to microseconds in 2025.
            open_time = open_time // 1000 if open_time > 10**14 else open_time
            # The engine stamps a bar with its close time.
            rows.append(",".join([str(open_time + HOUR_MS), *fields[1:6]]))

CSV.write_text("\n".join(rows) + "\n")
print(f"{len(rows) - 1} bars written to {CSV}")
