
# Parser2000

## Version

Current version: 1.0.0

## Overview

Parser2000 is a universal CSV data parser and viewer with filtering, multi-format output, and safe/destructive row operations. It features a Streamlit web interface for easy use.

## Features

- Auto-detects CSV file in `Data/`
- Data preview and filtering by column/value
- Multi-value filtering (YAML config)
- Output generation: CSV, JSON (`output.json`), YAML (`filter.yaml`)
- Remove row (danger zone, red warning)
- Insert row (safe zone, green warning)
- Reload data from disk
- Paging/lazy loading (via Streamlit)

## How to Use

1. **Install requirements**
   - Python 3.8+
   - `pip install streamlit pandas pyyaml`

2. **Prepare your data**
   - Place your CSV file in the `Data/` folder.

3. **Run the app**
   - In terminal: `streamlit run csv_streamlit_app.py`

4. **Web Interface**
   - Preview, filter, and download data
   - Update filter.yaml and output.json
   - Remove or insert rows (expander sections)
   - Reload data after changes

## File Descriptions

- `csv_streamlit_app.py`: Main Streamlit app
- `filter.yaml`: Stores filter config
- `output.json`: Stores output data
- `Data/`: Folder for your CSV file
- `README.md`: This guide

## Versioning

- All output files and objects now include a `version` field for traceability.

## Safety

- Row removal is hidden in a 'Danger Zone' with red warning
- Row insertion is in a 'Safe Zone' with green warning

## Support

For issues, contact the author or open an issue in your project tracker.
