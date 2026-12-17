"""Find video games by developer."""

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


def get_developer():
    return input("Enter the developer name: ").strip()


def filter_by_developer(games, developer):
    matches = []

    for game in games:
        if game[2].strip().lower() == developer.lower():
            matches.append(game)

    return matches


def display_games(games, developer):
    if not games:
        print("No video games found for that developer.")
        return

    print(f"\nVideo games developed by {developer}:")
    for game in games:
        print(f"- {game[0]} (Rating: {game[3]}, Genre: {game[1]})")


def main():
    file_path = get_file_path()
    developer = get_developer()
    games = read_games(file_path)
    matches = filter_by_developer(games, developer)
    display_games(matches, developer)


if __name__ == "__main__":
    main()
