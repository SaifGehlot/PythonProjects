import json
import csv
import os

INPUT_FILE = "api_data.json"
OUTPUT_FILE = "converted_data.json"

def load_json_data(filename):
  if not os.path.exists(filename):
    print("JSON file not found")
    return []

  with open(filename, "r", encoding="utf-8") as f:
    try:
      return json.load(f)
    except:
      print("Invalid JSON format")
