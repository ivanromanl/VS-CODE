"""Filter video games from a CSV file by ESRB rating."""

import csv

file_path = input("Enter the CSV file path: ")
selected_rating = input("Enter the ESRB rating to search for: ").strip().upper()

found = False

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader, None)

    for row in reader:
        if row:
            if row[3].strip().upper() == selected_rating:
                print(f"\nName: {row[0]}")
                print(f"Genre: {row[1]}")
                print(f"Developer: {row[2]}")
                print(f"ESRB rating: {row[3]}")
                found = True

if not found:
    print("No video games found with that ESRB rating.")
