"""Add a new Pokémon to an existing JSON list."""

import json
from pathlib import Path


def read_pokemon(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_new_pokemon():
    name = input("Name: ").strip()
    pokemon_type = input("Type: ").strip()
    level = int(input("Level: "))

    return {
        "name": name,
        "type": pokemon_type,
        "level": level
    }


def save_pokemon(file_path, pokemon_list):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(pokemon_list, file, indent=4, ensure_ascii=False)


def main():
    file_path = Path(__file__).with_name("pokemon_example.json")

    pokemon_list = read_pokemon(file_path)
    new_pokemon = get_new_pokemon()
    pokemon_list.append(new_pokemon)
    save_pokemon(file_path, pokemon_list)

    print(f"{new_pokemon['name']} added successfully.")


if __name__ == "__main__":
    main()
