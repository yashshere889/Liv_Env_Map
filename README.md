# Liverpool Environmental Sensor Map

**Repository:** [github.com/yashshere889/Liv_Env_Map](https://github.com/yashshere889/Liv_Env_Map)

Interactive map of Liverpool air-quality sensor locations (POIs) with daily averages for temperature, humidity, and particulate matter (PM1.0, PM2.5, PM10) from 2024 sensor readings.

## Contents

| Path | Description |
|------|-------------|
| `Liv_map.ipynb` | POI locations, data loading, and map generation |
| `Sensor_data/` | Quarterly CSV files (2024 Q1–Q4) per sensor |
| `liverpool_interactive_map.html` | Standalone map with date picker (open in a browser) |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Open `Liv_map.ipynb` in Jupyter or VS Code.
2. Run all cells in order (POIs → load `sensor_data` → build map).
3. Open `liverpool_interactive_map.html` in your browser.
4. Use the **date panel** (top right) to pick a day in 2024 and view daily averages at each POI.

**Marker colours:** blue = data available · orange = no readings that day · grey = no sensor CSV (Strand locations).

## Data

- **68** POI locations; **66** have matching sensor CSV files.
- Sensor files are named `{sensor_id}.csv` under quarter folders `data_aeternum_2024Q1`, etc.

## License

Add your license here if publishing publicly.
