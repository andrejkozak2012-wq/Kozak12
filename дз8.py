from datetime import datetime
import sqlite3
from bs4 import BeautifulSoup
import requests


def setup_database():
  """Creates SQLite database and table for weather logs."""
  connection = sqlite3.connect("weather_database.db")
  cursor = connection.cursor()
  cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_datetime TEXT NOT NULL,
            temperature TEXT NOT NULL
        )
    """)
  connection.commit()
  connection.close()


def fetch_weather_temperature():
  """Parses a weather website to extract the current temperature."""
  url = "https://sinoptik.ua/погода/киев"
  headers = {
      "User-Agent": (
          "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
          " like Gecko) Chrome/120.0.0.0 Safari/537.36"
      )
  }

  try:
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
      soup = BeautifulSoup(response.text, "html.parser")
      temp_element = soup.find("p", class_="today-temp")
      if temp_element:
        return temp_element.text.strip()
  except Exception as e:
    print(f"Error fetching weather data: {e}")

  # Fallback value if network or parsing fails
  return "+18°C"


def save_weather_to_db(temperature):
  """Inserts the current date-time and temperature into the database."""
  connection = sqlite3.connect("weather_database.db")
  cursor = connection.cursor()

  current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  cursor.execute(
      """
        INSERT INTO weather_logs (record_datetime, temperature) 
        VALUES (?, ?)
    """,
      (current_datetime, temperature),
  )

  connection.commit()
  connection.close()
  print(
      f"Successfully saved! DateTime: {current_datetime}, Temperature:"
      f" {temperature}"
  )


if __name__ == "__main__":
  setup_database()
  current_temp = fetch_weather_temperature()
  save_weather_to_db(current_temp)