from src.tile_metadata import TileMetadata
from src.tile_metadata import parse_tiles

def validate_positive_ratio(
        positive_ratio: float,
        ) -> None:
    if 0 > positive_ratio or positive_ratio > 1:
        # raise ValueError(f"ValueError: positive_ratio must be between 0 and 1. Received: {positive_ratio}")
        raise ValueError(
            f"positive_ratio must be between 0 and 1. "
            f"Received: {positive_ratio}"
        )


def summarize_tiles(
    tiles: list[dict],
    threshold: float = 0.05
) -> dict:
    # Convert dictionaries to objects
    parsed_tiles = parse_tiles(tiles)

    # Calculate and return statistics
    return summarize_tile_objects(parsed_tiles, threshold)


def summarize_tile_objects(
    tiles: list[TileMetadata],
    threshold: float = 0.05,
) -> dict:
    total_count = len(tiles)
    positive_ratio_count = 0
    negative_count = 0
    above_threshold_count = 0
    total_positive_ratio = 0
    for tile in tiles:
        positive_ratio = tile.positive_ratio

        validate_positive_ratio(positive_ratio)

        if tile.is_positive():
            positive_ratio_count += 1
            total_positive_ratio += positive_ratio
        elif positive_ratio == 0:
            negative_count += 1
        if tile.is_above_threshold(threshold):
            above_threshold_count += 1

    return {
        "total": total_count,
        "positive": positive_ratio_count,
        "negative": negative_count,
        "above_threshold": above_threshold_count,
        "mean_positive_ratio": (
            total_positive_ratio / total_count 
            if total_count > 0 
            else None)
        }