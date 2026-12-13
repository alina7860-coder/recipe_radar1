# RecipeRadar

RecipeRadar is a simple command-line app that suggests recipes based on the ingredients you have. It can also save your own recipes and show which ingredients are missing for each suggestion.

## Features

- Find recipes using a comma-separated list of ingredients
- See recipes you can make, plus partial matches and missing ingredients
- Add and save your own recipes
- List all saved recipes
- Store recipe data in `recipes.json`, created beside the Python script

## Requirements

- Python 3.9 or newer

No third-party packages are required.

## Run the app

1. Download or clone this repository.
2. Open a terminal in the folder containing `recipe_radar.py`.
3. Run:

   ```bash
   python recipe_radar.py
   ```

   On some systems, use `python3 recipe_radar.py` instead.

The first run creates `recipes.json` with these starter recipes: Pancakes, Omelette, Fried Rice, Tea, and Sandwich. Keep `recipes.json` beside `recipe_radar.py` so your saved recipes remain available between runs.

## Use it

Choose an option from the menu:

1. **Find recipes** — enter ingredients separated by commas, such as `egg, rice, oil, salt`.
2. **Add a recipe** — enter a name and its ingredients, separated by commas.
3. **List recipes** — display all recipes currently saved.
4. **Exit** — close the app.

Ingredient matching ignores capitalization and extra spaces. Suggestions are ordered with recipes you can make first, followed by recipes with fewer missing ingredients.

## Project files

```text
recipe-radar/
├── recipe_radar.py
├── recipes.json       # created automatically on first run
└── README.md
```

## Data format

Recipes are saved in `recipes.json` as a JSON object. Each recipe name maps to a list of ingredients. You can edit this file directly, but keep the JSON syntax valid.

## License

No license has been specified. Add a license before allowing others to reuse or distribute this project.
