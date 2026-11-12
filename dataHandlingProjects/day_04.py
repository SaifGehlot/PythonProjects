import os
import csv
from datetime import datetime
import requests

FILENAME = "weather_logs.csv"
API_KEY = "77155df06b52c18c00f34a2ba6ee5e07"

city = ""
# Keys are usually hidden in .env files but that is for later.

if not os.path.exists(FILENAME):
  with open(FILENAME, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "City", "Temperature", "Condition"])

def log_weather():
  city = input("Enter your city name: ").strip().lower()
  date = datetime.now().strftime("%Y-%m-%d")

  with open(FILENAME, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
      if row["Date"] == date and row["City"].lower() == city:
        print("Entry for city and date already exists")
        return

  try:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
      print("API Error")
      return

    temp = data["main"]["temp"]
    condition = data["weather"][0]["main"]

    with open(FILENAME, "a", newline="", encoding="utf-8") as f:
      writer = csv.writer(f)
      writer.writerow([date, city.title(), temp, condition])
      print(f"Logged: {temp} {condition} in {city.title()} on {date}")
  except Exception as e:
    print("Failed to make API call 😭")

def view_log():
  with open(FILENAME, "r", newline="", encoding="utf-8") as f:
    reader = list(csv.reader(f))
    if len(reader) <= 1:
      print("No Entries")
      return
    for row in reader[1:]:
      print(f"{row[0]} : {row[1]} : {row[2]}")

def main():
  while True:
    print("Real Time Weather Application")
    print("1. Add Weather Log")
    print("2. View Weather Log")

    choice = input("Choose an option: ").strip()

    match choice:
      case "1": log_weather()
      case "2": view_log()
      case _: print("Invalid choice ❌")

if __name__ == "__main__":
  main()