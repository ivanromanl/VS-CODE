"""Add a new Pokémon to the JSON list from the lesson."""

import json
import math
from pathlib import Path


def read_pokemon(file_path):
    """Read the existing Pokémon list."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            pokemon_list = json.load(file)
    except FileNotFoundError:
        print("File not found. Place pokemon.json next to add_pokemon.py.")
        return None
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Invalid JSON. Check the contents of pokemon.json.")
        return None
    except OSError:
        print("Cannot read pokemon.json. Check the file permissions.")
        return None

    if not isinstance(pokemon_list, list):
        print("Expected a list in pokemon.json. Check the square brackets.")
        return None

    return pokemon_list


def get_integer(prompt):
    """Ask again until the user enters a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number, such as 5.")


def get_weight():
    """Ask for a finite weight in kilograms."""
    while True:
        try:
            weight = float(input("Weight in kg: ").replace(",", "."))
            if math.isfinite(weight):
                return weight
        except ValueError:
            print("Please enter a number, such as 9.5.")
            continue
        print("Please enter a finite number.")


def get_stats():
    """Ask for the six stats."""
    return {
        "hp": get_integer("HP: "),
        "attack": get_integer("Attack: "),
        "defense": get_integer("Defense: "),
        "sp_attack": get_integer("Special attack: "),
        "sp_defense": get_integer("Special defense: "),
        "speed": get_integer("Speed: ")
    }


def get_new_pokemon():
    """Ask for the new Pokémon's information."""
    name = input("Name: ").strip()
    pokemon_type = input("Type: ").strip()
    level = get_integer("Level: ")
    weight = get_weight()
    shiny = input("Is it shiny? (yes/no): ").strip().lower()
    while shiny not in ("yes", "no"):
        shiny = input("Please enter yes or no: ").strip().lower()

    item = input("Held item (press Enter for none): ").strip()
    if not item:
        item = None

    skills = []
    for skill in input("Skills separated by commas: ").split(","):
        if skill.strip():
            skills.append(skill.strip())

    return {
        "name": name,
        "type": pokemon_type,
        "level": level,
        "weight_kg": weight,
        "is_shiny": shiny == "yes",
        "held_item": item,
        "skills": skills,
        "stats": get_stats()
    }


def save_pokemon(file_path, pokemon_list):
    """Save the complete Pokémon list."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(pokemon_list, file, indent=4, ensure_ascii=False)


def main():
    """Load the list, add one Pokémon and save the result."""
    file_path = Path(__file__).with_name("pokemon.json")
    pokemon_list = read_pokemon(file_path)
    if pokemon_list is None:
        return

    new_pokemon = get_new_pokemon()
    pokemon_list.append(new_pokemon)
    save_pokemon(file_path, pokemon_list)
    print(f"{new_pokemon['name']} added successfully.")


if __name__ == "__main__":
    main()
