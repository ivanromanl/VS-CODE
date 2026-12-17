"""Count video games by genre in a CSV file."""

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


def count_by_genre(games):
    genre_counts = {}

    for game in games:
        genre = game[1].strip()
        if genre in genre_counts:
            genre_counts[genre] += 1
        else:
            genre_counts[genre] = 1

    return genre_counts


def display_counts(genre_counts):
    if not genre_counts:
        print("No video games found.")
        return

    print("\nGenres found:")
    for genre in sorted(genre_counts):
        print(f"{genre}: {genre_counts[genre]}")


def main():
    file_path = get_file_path()
    games = read_games(file_path)
    genre_counts = count_by_genre(games)
    display_counts(genre_counts)


if __name__ == "__main__":
    main()
