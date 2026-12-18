from pathlib import Path
import json
from src.tile_loader import load_tiles
from src.tile_statistics import summarize_tiles


def process_tiles(
        input_path: Path, 
        output_path: Path,
        threshold: float = 0.05,
) -> dict:
    # Loaded and validation
    content = load_tiles(input_path)

    # Statistic and Save
    statistics = summarize_tiles(content, threshold)
    
    serialized = json.dumps(statistics)
    output_path.write_text(serialized, encoding="utf-8")
    
    # Return
    return statistics

# if __name__ == "__main__":
#     file_path = Path("data/tiles.json")
#     output_path = Path("data/output.json")
#     process_tiles(file_path, output_path)
