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
    total_count = len(tiles)
    positive_ratio_count = 0
    negative_count = 0
    above_threshold_count = 0
    total_positive_ratio = 0
    for tile in tiles:
        positive_ratio = tile["positive_ratio"]

        validate_positive_ratio(positive_ratio)

        if positive_ratio > 0:
            positive_ratio_count += 1
            total_positive_ratio += positive_ratio
        elif positive_ratio == 0:
            negative_count += 1
        if positive_ratio >= threshold:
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

if __name__ == "__main__":
    tiles = [
        {"id": "T01", "positive_ratio": 0.12},
        {"id": "T02", "positive_ratio": 0.00},
        {"id": "T03", "positive_ratio": 0.03},
        {"id": "T04", "positive_ratio": 0.18},
        {"id": "T05", "positive_ratio": 0.00},
    ]
    result = summarize_tiles(tiles)
    print(result)
