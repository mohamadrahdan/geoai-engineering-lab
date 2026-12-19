from dataclasses import dataclass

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


def filter_tiles(
        tiles: list[dict],
        threshold: float = 0.05,
        ) -> list[TileMetadata]:
    parsed_tiles = parse_tiles(tiles)
    final_list = []
    for tile in parsed_tiles:
        if tile.is_above_threshold(threshold):
            final_list.append(tile)

    return(final_list)

if __name__ == "__main__":
    # tiles = []
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.02},
        {"tile_id": "T02", "positive_ratio": 0.05},
        {"tile_id": "T03", "positive_ratio": 0.18},
        {"tile_id": "T04", "positive_ratio": 0.00},
        {"tile_id": "T05", "positive_ratio": 0.35},
    ]
    result = filter_tiles(tiles, 0.05)
    print(result)
