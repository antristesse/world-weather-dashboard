# World Weather Dashboard

This project collects current weather data from the Time and Date Weather Around the World website. Selenium loads the webpage, and Pandas extracts, cleans, and saves the data for analysis and visualization.

## Project Features

The project collects:

- City
- Country
- Weather condition
- Temperature
- Wind speed
- Local time
- Scraping timestamp

The project saves the original and cleaned data as CSV files. It also imports both files into separate tables in a SQLite database and displays the cleaned data in an interactive Streamlit dashboard.

## Files

- `scrape_weather.py` — scrapes and cleans the weather data
- `load_database.py` — imports the CSV files into SQLite
- `streamlit_app.py` — creates the interactive weather dashboard
- `weather_raw.csv` — original scraped data
- `weather_clean.csv` — cleaned weather data
- `weather.db` — SQLite database
- `requirements.txt` — required Python packages

## Setup

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Run the Project

Scrape and clean the weather data:

```bash
python scrape_weather.py
```

Create the SQLite database:

```bash
python load_database.py
```

Start the Streamlit dashboard:

```bash
python -m streamlit run streamlit_app.py
```

## Dashboard

The dashboard includes:

- A country selection filter
- Weather summary metrics
- A chart of the ten hottest cities
- A temperature distribution chart
- A temperature and wind speed comparison
- A table containing the filtered weather data

The charts and summary metrics update when a country is selected.

## Dashboard Preview

![World Weather Dashboard](dashboard_screenshot.png)

## Database

The SQLite database contains two tables:

- `weather_raw`
- `weather_clean`

The Streamlit dashboard reads the cleaned weather data from the `weather_clean` table.

## Data Source

[Time and Date: Weather Around the World](https://www.timeanddate.com/weather/)