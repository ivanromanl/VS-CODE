"""Add a new Pokémon to the JSON list from the lesson."""

import json
from pathlib import Path


def read_pokemon(file_path):
    """Read the existing Pokémon list."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_stats():
    """Ask for the six stats."""
    return {
        "hp": int(input("HP: ")),
        "attack": int(input("Attack: ")),
        "defense": int(input("Defense: ")),
        "sp_attack": int(input("Special attack: ")),
        "sp_defense": int(input("Special defense: ")),
        "speed": int(input("Speed: "))
    }


def get_new_pokemon():
    """Ask for the new Pokémon's information."""
    name = input("Name: ").strip()
    pokemon_type = input("Type: ").strip()
    level = int(input("Level: "))
    weight = float(input("Weight in kg: "))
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
    new_pokemon = get_new_pokemon()
    pokemon_list.append(new_pokemon)
    save_pokemon(file_path, pokemon_list)
    print(f"{new_pokemon['name']} added successfully.")


if __name__ == "__main__":
    main()
