import sqlite3
import pandas as pd


database_file = "weather.db"

try:
    raw_df = pd.read_csv("weather_raw.csv")
    clean_df = pd.read_csv("weather_clean.csv")

    with sqlite3.connect(database_file) as conn:
        raw_df.to_sql(
            "weather_raw",
            conn,
            if_exists="replace",
            index=False
        )

        clean_df.to_sql(
            "weather_clean",
            conn,
            if_exists="replace",
            index=False
        )

        raw_count = conn.execute(
            "SELECT COUNT(*) FROM weather_raw"
        ).fetchone()[0]

        clean_count = conn.execute(
            "SELECT COUNT(*) FROM weather_clean"
        ).fetchone()[0]

        print(f"weather_raw table: {raw_count} rows")
        print(f"weather_clean table: {clean_count} rows")
        print(f"Created {database_file}")

except FileNotFoundError as error:
    print(f"CSV file not found: {error}")

except (sqlite3.Error, pd.errors.ParserError) as error:
    print(f"Error: {error}")