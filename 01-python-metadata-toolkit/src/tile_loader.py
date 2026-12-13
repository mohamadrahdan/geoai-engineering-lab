import json
from pathlib import Path

def load_tiles(file_path: Path) -> list[dict]:
    # 1. Read the file
    data = file_path.read_text(encoding="utf-8")
    # 2. Deserialize the JSON content
    content = json.loads(data)

    validate_tile_structure(content)

    # 3. Return the data
    return content

def validate_tile_structure(tiles: list[dict]) -> None:
    # 1. Validate the main data type
    if not isinstance(tiles, list):
        raise ValueError("Expected a list of tiles.")

    # 2. Iterate over all tiles
    for tile in tiles:
        # 3. Validate each tile's type
        if not isinstance(tile, dict):
            raise ValueError("Each tile must be a dictionary.")
        # 4. Check required keys
        if "positive_ratio" not in tile:
            raise ValueError("Missing positive_ratio.")
        if "tile_id" not in tile:
            raise ValueError("Missing tile_id.")
        

if __name__ == "__main__":
    file_path = Path("data/tiles.json")
    # file_path = Path("data/tiles_missing.json")
    # file_path = Path("data/tiles_invalid.json")
    try:
        result = load_tiles(file_path)
        print(result)
        print(type(result))

    except FileNotFoundError:
        print("Input file was not found.")
    except json.JSONDecodeError:
        print("Invalid JSON content.")