# GeoTech Account Takeover Investigation (Data Analyst Intern Take-Home)

## Project Structure
```text
geotech-fraud-case/
├── data/
│   ├── customers.csv           # Baseline customer profiles (Thao, Minh, Lan)
│   ├── transactions.csv        # September 2020 transaction logs (normalized to GMT+7)
│   └── data_dictionary.docx  # Schema specifications, validation rules & assumptions
├── src/
│   ├── part1_analysis.ipynb    # Data quality checks, Haversine kinematics & SQLite link query
│   └── part2_signals.ipynb     # Rule precision/recall evaluation & new ATO detection signal
├── tests/
│   └── test_data_quality.py    # Automated unit tests executing directly against part1_analysis.ipynb
├── report/
│   └── Report.pdf              # Final 3-page investigation report, AI agent design & verdict appendix
├── requirements.txt            # Required Python packages (pandas, numpy, pytest, jupyter)
└── README.md                   # Setup and execution instructions
```

## Setup & Execution

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Analysis Notebooks (Parts 1 & 2):**
   Open `src/part1_analysis.ipynb` and `src/part2_signals.ipynb` in VS Code or Jupyter and execute all cells sequentially:
   ```bash
   jupyter notebook src/
   ```

3. **Run Data-Quality Unit Tests:**
   ```bash
   pytest -v
   ```