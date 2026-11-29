"""下载课程市场收益率与各期 ALFRED 历史版本。已有的有效原档直接复用。"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pandas as pd


BASE = Path(__file__).resolve().parent
DATA = BASE / "datasets"
COURSE = "https://gitee.com/beta-alpha/python-and-data-analysis/raw/137a520478c1241894a957dce9fdf4759715531d/datasets/Marketret_mon_stock2025.csv"
SERIES = "DCOILBRENTEU"
COURSE_SHA256 = "10e28206879c56694ae39a7ba4aff5e392eaac8f5a9ba3c040edf1c145cb0aaf"


def download(url, path, required_header):
    if path.exists():
        with path.open("rb") as stream:
            if required_header in stream.readline():
                return
        raise ValueError(f"现有文件表头与指定来源不符，请检查 {path}")

    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(4):
        try:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
                temporary = Path(temp.name)
            try:
                if shutil.which("curl"):
                    subprocess.run(
                        ["curl", "--silent", "--show-error", "--fail", "--location",
                         "--connect-timeout", "10", "--max-time", "30", "--output",
                         str(temporary), url], check=True, capture_output=True,
                    )
                else:
                    req = Request(url, headers={"User-Agent": "Python course data download"})
                    with urlopen(req, timeout=30) as response, temporary.open("wb") as dest:
                        shutil.copyfileobj(response, dest)
                with temporary.open("rb") as stream:
                    header = stream.readline()
                    if required_header not in header or not stream.readline().strip():
                        raise ValueError(f"下载响应与 CSV 版本不符：{path.name}")
                os.replace(temporary, path)
                return
            finally:
                temporary.unlink(missing_ok=True)
        except (OSError, ValueError, subprocess.CalledProcessError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def load_vintage(row):
    vintage = pd.Timestamp(row.vintage_date)
    oil_month = pd.Period(row.oil_month, freq="M")
    start = (oil_month - 12).start_time.date().isoformat()
    end = oil_month.end_time.date().isoformat()
    url = "https://alfred.stlouisfed.org/graph/alfredgraph.csv?" + urlencode({
        "id": SERIES, "cosd": start, "coed": end, "vintage_date": vintage.date().isoformat(),
    })
    path = DATA / "alfred_raw" / f"{vintage:%Y-%m-%d}.csv"
    download(url, path, f"observation_date,{SERIES}_{vintage:%Y%m%d}".encode())
    return {
        **row._asdict(), "source_url": url,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "download_date_utc": datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).date().isoformat(),
    }


def main():
    calendar = pd.read_csv(DATA / "forecast_calendar.csv", dtype=str)
    market_file = DATA / "Marketret_mon_stock2025.csv"
    download(COURSE, market_file, b'"MarketR"')
    if hashlib.sha256(market_file.read_bytes()).hexdigest() != COURSE_SHA256:
        raise ValueError("市场收益率文件与指定课程版本的 SHA256 不一致。")
    with ThreadPoolExecutor(max_workers=5) as pool:
        records = list(pool.map(load_vintage, calendar.itertuples(index=False)))
    manifest = pd.DataFrame(records)
    existing = DATA / "source_manifest.csv"
    if existing.exists():
        prior = pd.read_csv(existing, dtype=str).set_index("vintage_date")
        current = manifest.set_index("vintage_date")
        if not prior["sha256"].equals(current["sha256"]):
            raise ValueError("下载文件与已记录版本的 SHA256 不同，请核对历史版本。")
    else:
        manifest.to_csv(existing, index=False)
    print(f"已核验 {len(manifest)} 个预测时点的历史油价文件。")


if __name__ == "__main__":
    main()
