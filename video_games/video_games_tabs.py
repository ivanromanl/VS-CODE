"""Save video game information to a tab-separated file."""

import csv

number_of_games = int(input("How many video games do you want to enter? "))
file_path = input("Enter the output TSV file path: ")

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, delimiter="\t")
    writer.writerow(["name", "genre", "developer", "esrb_rating"])

    for index in range(number_of_games):
        print(f"\nVideo game {index + 1}")

        name = input("Name: ")
        genre = input("Genre: ")
        developer = input("Developer: ")
        esrb_rating = input("ESRB rating: ")

        writer.writerow([name, genre, developer, esrb_rating])

print(f"\nVideo games saved to {file_path}")
