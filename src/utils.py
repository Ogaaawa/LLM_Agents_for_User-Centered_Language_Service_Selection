import json

def load_json(filepath: str):
    """
    Loads a JSON file from the specified path and returns its content.

    Args:
        filepath (str): The path to the JSON file to load.

    Returns:
        dict or list: The content of the JSON file.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] File not found: {filepath}")
        raise
    except json.JSONDecodeError:
        print(f"[ERROR] Failed to parse JSON: {filepath}")
        raise
