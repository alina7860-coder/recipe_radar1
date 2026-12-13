"""RecipeRadar: suggest recipes from ingredients you have.

Run: python recipe_radar.py
Recipes are stored in recipes.json beside this file and persist between runs.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("recipes.json")
STARTER_RECIPES = {
    "Pancakes": {"flour", "milk", "egg", "sugar"},
    "Omelette": {"egg", "salt", "oil"},
    "Fried Rice": {"rice", "egg", "vegetables", "oil", "salt"},
    "Tea": {"tea", "water", "milk", "sugar"},
    "Sandwich": {"bread", "butter", "cheese"},
}


def load_recipes() -> dict[str, set[str]]:
    if not DATA_FILE.exists():
        save_recipes(STARTER_RECIPES)
    try:
        raw = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return {name: {str(item).strip().lower() for item in items}
                for name, items in raw.items()}
    except (OSError, json.JSONDecodeError, AttributeError):
        print("Could not read recipes.json. Starting with the sample recipes.")
        return {name: set(items) for name, items in STARTER_RECIPES.items()}


def save_recipes(recipes: dict[str, set[str]]) -> None:
    data = {name: sorted(items) for name, items in sorted(recipes.items())}
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def parse_ingredients(text: str) -> set[str]:
    return {part.strip().lower() for part in text.split(",") if part.strip()}


def suggest_recipes(recipes: dict[str, set[str]], available: set[str]):
    results = []
    for name, required in recipes.items():
        missing = required - available
        results.append((name, required, missing))
    return sorted(results, key=lambda row: (len(row[2]) != 0, len(row[2]), row[0].lower()))


def show_suggestions(recipes: dict[str, set[str]], available: set[str]) -> None:
    if not available:
        print("Please enter at least one ingredient.")
        return
    print("\nRecipe suggestions (best matches first):")
    for name, required, missing in suggest_recipes(recipes, available):
        if not missing:
            print(f"  {name} — you can make it! (all {len(required)} ingredients available)")
        elif len(missing) < len(required):
            print(f"  {name} — partly possible; missing: {', '.join(sorted(missing))}")
        else:
            print(f"  {name} — missing: {', '.join(sorted(missing))}")


def add_recipe(recipes: dict[str, set[str]]) -> None:
    name = input("Recipe name: ").strip()
    if not name:
        print("Recipe name cannot be empty.")
        return
    ingredients = parse_ingredients(input("Ingredients (comma-separated): "))
    if not ingredients:
        print("Add at least one ingredient; recipe was not saved.")
        return
    recipes[name] = ingredients
    save_recipes(recipes)
    print(f"Saved {name} to {DATA_FILE.name}.")


def main() -> None:
    recipes = load_recipes()
    print("=== RecipeRadar: What Can I Cook Today? ===")
    while True:
        print("\n1. Find recipes  2. Add a recipe  3. List recipes  4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            available = parse_ingredients(input("Ingredients you have (comma-separated): "))
            show_suggestions(recipes, available)
        elif choice == "2":
            add_recipe(recipes)
        elif choice == "3":
            if not recipes:
                print("No recipes saved yet.")
            else:
                for name, items in sorted(recipes.items(), key=lambda row: row[0].lower()):
                    print(f"  {name}: {', '.join(sorted(items))}")
        elif choice == "4":
            print("Good luck cooking!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
