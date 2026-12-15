from dataclasses import dataclass
from tile_loader import load_tiles
from pathlib import Path

@dataclass
class TileMetadata:
    tile_id: str
    positive_ratio: float

    def is_positive(self) -> bool:
        return self.positive_ratio > 0
    
    def is_above_threshold(self, threshold: float = 0.05) -> bool:
        return self.positive_ratio >= threshold

def parse_tiles(tiles: list[dict]) -> list[TileMetadata]:
    parsed_tiles = []
    for tile in tiles:
        instance = TileMetadata(tile["tile_id"], tile["positive_ratio"])
        parsed_tiles.append(instance)

    return parsed_tiles
