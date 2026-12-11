"""Find video games in a CSV file by developer."""

import csv

file_path = input("Enter the CSV file path: ")
selected_developer = input("Enter the developer name: ").strip()

found = False

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader, None)

    for row in reader:
        if row:
            if row[2].strip().lower() == selected_developer.lower():
                if not found:
                    print(f"\nVideo games developed by {selected_developer}:")

                print(f"- {row[0]} (Rating: {row[3]}, Genre: {row[1]})")
                found = True

if not found:
    print("No video games found for that developer.")
