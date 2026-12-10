import os
import json
import csv

INPUT_FILE = "converted_data.csv"
OUTPUT_FILE = "converted_data.json"

def load_csv_data(filename):
  if not os.path.exists(filename):
    print("CSV file not found")
    return []

  with open(filename, "r", encoding="utf-8") as f:
    try:
      reader = csv.DictReader(f)
      data = list(reader)
      return data
    except:
      print("Invalid CSV format")

def convert_to_json(data, output_file):
  if not data:
    print("No Data to convert")
    return []

  with open(output_file, "w", newline="", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

  print(f"Converted {len(data)} records to {output_file}")

def preview_data(data, count=3):
  for record in data[:count]:
    print(json.dumps(record, indent=2))
    print("........")

def main():
  data = load_csv_data(INPUT_FILE)
  convert_to_json(data, OUTPUT_FILE)
  preview_data(data)

if __name__ == "__main__":
  main()