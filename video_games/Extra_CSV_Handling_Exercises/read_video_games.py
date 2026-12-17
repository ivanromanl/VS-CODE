"""Read video game information from a CSV file."""

import csv


def get_file_path():
    return input("Enter the CSV file path: ").strip()


def read_games(file_path):
    games = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if len(row) >= 4:
                games.append(row)

    return games


def display_games(games):
    if not games:
        print("No video games found.")
        return

    for game in games:
        print(f"Name: {game[0]}")
        print(f"Genre: {game[1]}")
        print(f"Developer: {game[2]}")
        print(f"ESRB rating: {game[3]}")
        print()


def main():
    file_path = get_file_path()
    games = read_games(file_path)
    display_games(games)


if __name__ == "__main__":
    main()
