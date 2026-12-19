"""Write and read video game data in a JSON file."""

import json
from pathlib import Path


def save_game(file_path, game):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(game, file, indent=4)


def read_game(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    file_path = Path(__file__).with_name("game_example.json")

    game = {
        "name": "Minecraft",
        "genre": "Sandbox",
        "developer": "Mojang",
        "esrb_rating": "E10+"
    }

    save_game(file_path, game)
    saved_game = read_game(file_path)

    print(f"Name: {saved_game['name']}")
    print(f"Genre: {saved_game['genre']}")
    print(f"Developer: {saved_game['developer']}")
    print(f"ESRB rating: {saved_game['esrb_rating']}")


if __name__ == "__main__":
    main()
