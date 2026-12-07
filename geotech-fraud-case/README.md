# GeoTech Account Takeover Investigation (Data Analyst Intern Take-Home)

## Project Structure
```
geotech-fraud-case/
├── data/
│   ├── customers.csv        # Customer baseline profiles
│   └── transactions.csv     # September 2020 transaction logs (GMT+7)
├── src/
│   ├── part1_analysis.py    # Data quality validation, Haversine distance & implied speed
│   ├── part1_queries.sql    # DuckDB / SQLite queries for shared device & IP links
│   └── part2_signals.py     # New detection signal implementation
├── tests/
│   └── test_data_quality.py # Unit tests for invalid coordinates, IPs, and speed edge cases
├── report/
│   └── writeup.md           # Full answers, methodology, and AI agent flow diagram
├── requirements.txt
└── README.md
```

## Setup & Execution
```bash
pip install -r requirements.txt
python src/part1_analysis.py
pytest tests/
```
