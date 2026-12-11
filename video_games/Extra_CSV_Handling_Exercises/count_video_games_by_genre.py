"""Count video games by genre in a CSV file."""

import csv

file_path = input("Enter the CSV file path: ")
genre_counts = {}

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader, None)

    for row in reader:
        if row:
            genre = row[1].strip()

            if genre in genre_counts:
                genre_counts[genre] += 1
            else:
                genre_counts[genre] = 1

if genre_counts:
    print("\nGenres found:")

    for genre in sorted(genre_counts):
        print(f"{genre}: {genre_counts[genre]}")
else:
    print("No video games found.")
