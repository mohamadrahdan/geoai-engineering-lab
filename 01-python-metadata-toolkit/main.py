from pathlib import Path
from src.tile_pipeline import process_tiles


if __name__ == "__main__":
    input_path = Path("data/tiles.json")
    output_path = Path("data/output.json")

    result = process_tiles(input_path, output_path)
    print(result)

