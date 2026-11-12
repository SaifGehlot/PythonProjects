import os
import csv
import requests

FILENAME = "brawlstats.csv"

if not os.path.exists(FILENAME):
  with open(FILENAME, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Usernae", "Trophies", "Ranked Tier"])

def playerstats():
  pass

def main():
  while True:
    print("\nWELCOME TO BRAWL STARS ANALYTICS\n")
    print("1. View Player Stats")
    print("2. Exit \n")

    try:
      choice = input("Choose an option ").strip()
      match choice:
        case 1: playerstats()
        case 2: break
        case _: print("Invalid choice ❌")
    except ValueError:
      print("Enter a number value")

if __name__ == "__main__":
  main()