import json

from src.config import DATA_FILE


def load_expenses() -> list:
    """
    Load all expenses from the JSON file.
    """

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses: list) -> None:
    """
    Save expenses to the JSON file.
    """

    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)