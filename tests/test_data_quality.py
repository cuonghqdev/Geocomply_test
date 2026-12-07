import json
from pathlib import Path
import pandas as pd
import pytest


def _load_notebook_namespace() -> dict:
    """Load functions defined in code cells of src/part1_analysis.ipynb."""
    repo_root = Path(__file__).resolve().parent.parent
    nb_path = repo_root / "src" / "part1_analysis.ipynb"
    nb_data = json.loads(nb_path.read_text(encoding="utf-8"))

    namespace = {}
    for cell in nb_data.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        source = "".join(cell.get("source", []))
        # Skip display/print execution lines while loading imports and function definitions
        filtered_lines = [
            line for line in source.splitlines()
            if not line.strip().startswith(("display(", "print(", "df_", "run_unit_tests()", "conn ", "sql_"))
        ]
        exec("\n".join(filtered_lines), namespace)
    return namespace


NB = _load_notebook_namespace()
preprocess_data = NB["preprocess_data"]
is_valid_coord = NB["is_valid_coord"]
is_valid_ip = NB["is_valid_ip"]
analyze_transactions = NB["analyze_transactions"]


def _sample_customers() -> pd.DataFrame:
    return pd.DataFrame([
        {"customer": "Thao", "home": "Ho Chi Minh City", "usual_device": "F4:5C:89:A3:03:A7", "notes": ""},
        {"customer": "Lan", "home": "Hanoi", "usual_device": "D8:BB:2C:71:0E:5A", "notes": ""},
    ])


def test_preprocess_cleans_whitespace_and_formats():
    raw_tx = pd.DataFrame([
        {
            "tx_id": 1,
            "customer": "Thao",
            "time_gmt7": "9/2/2020\n18:43",
            "amount_vnd": "1,000,000",
            "vendor": "Tiki",
            "latitude": 10.7721095,
            "longitude": 106.6982784,
            "ip_address": "118.69.35.\n205",
            "device_id": "f4:5c:89:a3:03:a7 ",
        }
    ])
    cleaned = preprocess_data(raw_tx, _sample_customers())
    assert cleaned.loc[0, "amount_vnd"] == 1000000
    assert cleaned.loc[0, "ip_address"] == "118.69.35.205"
    assert bool(cleaned.loc[0, "is_usual_device"]) is True


def test_coordinate_and_ip_validation():
    assert is_valid_coord(10.7721, 106.6982) is True
    assert is_valid_coord(-92.253425, -12.568422) is False  # Tx #7 invalid latitude
    assert is_valid_ip("118.69.35.205") is True
    assert is_valid_ip("156.33.341.9") is False  # Tx #9 octet > 255


def test_invalid_coord_excluded_from_speed_chain():
    sample_tx = pd.DataFrame([
        {"tx_id": 6, "customer": "Thao", "time_gmt7": "9/16/2020 21:15", "amount_vnd": 3200000,
         "vendor": "Adidas", "latitude": -30.418506, "longitude": -131.569966,
         "ip_address": "173.166.175.121", "device_id": "00:9D:6B:0D:03:0C"},
        {"tx_id": 7, "customer": "Thao", "time_gmt7": "9/18/2020 23:40", "amount_vnd": 3500000,
         "vendor": "Chanel", "latitude": -92.253425, "longitude": -12.568422,
         "ip_address": "98.139.212.180", "device_id": "86310E68-9C9A-437E-9EA7-58CCD3DEB168"},
        {"tx_id": 8, "customer": "Thao", "time_gmt7": "9/19/2020 20:42", "amount_vnd": 2000000,
         "vendor": "Lazada", "latitude": 38.897197, "longitude": -77.037511,
         "ip_address": "156.33.242.9", "device_id": "A8:20:66:58:8D:41"},
    ])
    res = analyze_transactions(sample_tx, _sample_customers())
    assert pd.isna(res.loc[res["tx_id"] == 7, "speed_kmh"].iloc[0])
    assert res.loc[res["tx_id"] == 8, "prev_valid_tx"].iloc[0] == 6