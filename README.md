# Happiness Data Explorer (Streamlit App)

This project visualizes the relationship between economic and social factors and their impact on happiness levels using interactive data analysis.

## Features
- Dropdowns to select X-axis and Y-axis variables (GDP / Happiness / Generosity)
- Loads data from `happy.csv`
- Interactive Plotly scatter chart

## Tech Stack
- Python
- Streamlit
- Pandas
- Plotly Express

## Project Structure
- `main.py` — Streamlit application
- `happy.csv` — dataset file (must be present in the same folder)

## Setup

### 1) Install dependencies
```bash
pip install streamlit pandas plotly
```

### 2) Run the app
From the project directory:
```bash
streamlit run main.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) to open in your browser.

## Notes
- If you see a `FileNotFoundError` for `happy.csv`, make sure `happy.csv` is in the same directory where you run `streamlit run main.py`.
