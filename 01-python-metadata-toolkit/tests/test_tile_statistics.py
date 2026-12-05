import pytest
from src.tile_statistics import summarize_tiles

def test_summarize_tiles_normal_case() -> None:
    # Arrange
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.12},
        {"tile_id": "T02", "positive_ratio": 0.00},
        {"tile_id": "T03", "positive_ratio": 0.03},
        {"tile_id": "T04", "positive_ratio": 0.18},
        {"tile_id": "T05", "positive_ratio": 0.00},
    ]
    #Act
    actual = summarize_tiles(tiles)
    # Assert
    assert actual["total"] == 5
    assert actual["positive"] == 3
    assert actual["negative"] == 2
    assert actual["above_threshold"] == 2
    assert actual["mean_positive_ratio"] == pytest.approx(0.066)

def test_summarize_tiles_empty_input() -> None:
    # Arrange
    tiles = []
    #Act
    actual = summarize_tiles(tiles)
    # Assert
    assert actual["total"] == 0
    assert actual["positive"] == 0
    assert actual["negative"] == 0
    assert actual["above_threshold"] == 0
    assert actual["mean_positive_ratio"] is None

def test_summarize_tiles_all_negative() -> None:
    # Arrange
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.0},
        {"tile_id": "T02", "positive_ratio": 0.0},
        {"tile_id": "T03", "positive_ratio": 0.0},
    ]
    #Act
    actual = summarize_tiles(tiles)
    # Assert
    assert actual["total"] == 3
    assert actual["positive"] == 0
    assert actual["negative"] == 3
    assert actual["above_threshold"] == 0
    assert actual["mean_positive_ratio"] == 0

def test_summarize_tiles_all_positive() -> None:
    # Arrange
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.02},
        {"tile_id": "T02", "positive_ratio": 0.05},
        {"tile_id": "T03", "positive_ratio": 0.08},
        {"tile_id": "T04", "positive_ratio": 1.00},
    ]
    #Act
    actual = summarize_tiles(tiles)
    # Assert
    assert actual["total"] == 4
    assert actual["positive"] == 4
    assert actual["negative"] == 0
    assert actual["above_threshold"] == 3
    assert actual["mean_positive_ratio"] == pytest.approx(0.2875)