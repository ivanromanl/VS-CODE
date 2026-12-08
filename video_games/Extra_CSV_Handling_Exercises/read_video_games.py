"""Read video games information from a CSV file."""

import csv

file_path = input("Enter the CSV file path: ")

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader, None)

    for row in reader:
        if row:
            print(f"Name: {row[0]}")
            print(f"Genre: {row[1]}")
            print(f"Developer: {row[2]}")
            print(f"ESRB rating: {row[3]}")
            print()
