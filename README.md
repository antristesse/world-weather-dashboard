# World Weather Dashboard

This project collects current weather data from the Time and Date Weather Around the World website. Selenium loads the webpage, and Pandas extracts, cleans, and saves the data for analysis and visualization.

## Current Progress

The project collects:

- City
- Country
- Weather condition
- Temperature
- Wind speed
- Local time
- Scraping timestamp

The project saves the original and cleaned data as CSV files. It also imports both files into separate tables in a SQLite database.

## Files

- `scrape_weather.py` — scrapes and cleans the weather data
- `load_database.py` — imports the CSV files into SQLite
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

## Database

The SQLite database contains two tables:

- `weather_raw`
- `weather_clean`

## Data Source

[Time and Date: Weather Around the World](https://www.timeanddate.com/weather/)

## Future Development

The project will later use Streamlit to display interactive weather visualizations.