import pytest
from src.tile_metadata import TileMetadata
from src.tile_metadata import parse_tiles

def test_tile_metadata_creation():
    # Arrange
    tile_id = "T01"
    positive_ratio = 0.12
    # Act
    tile =  TileMetadata(tile_id, positive_ratio)
    # print("tile", tile)
    # Assert
    assert tile.tile_id == "T01"
    assert tile.positive_ratio == 0.12

@pytest.mark.parametrize(
        "positive_ratio, expected",
        [
            (0.12, True),
            (0.00, False),
            (1.00, True),
        ]

    )
def test_tile_metadata_is_positive(
    positive_ratio: float,
    expected: bool,
    ):
    # Arrange
    tile = TileMetadata("T01", positive_ratio)
    # Act
    actual = tile.is_positive()
    # Assert
    assert actual == expected


@pytest.mark.parametrize(
        "positive_ratio, threshold, expected",
        [
            (0.03, 0.05, False),
            (0.05, 0.05, True),
            (0.12, 0.05, True),
            (0.12, 0.20, False),
            (0.20, 0.20, True),
        ]
    )
def test_tile_metadata_is_above_threshold(
    positive_ratio: float,
    threshold: float,
    expected: bool,
    ):
    # Arrange
    tile = TileMetadata("T01", positive_ratio)
    # Act
    actual = tile.is_above_threshold(threshold)
    # Assert
    assert actual == expected


def test_parse_tiles():
    # Arrange
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.02},
        {"tile_id": "T02", "positive_ratio": 0.05},
        {"tile_id": "T03", "positive_ratio": 0.08},
        {"tile_id": "T04", "positive_ratio": 1.00},
    ]
    # Act
    actual = parse_tiles(tiles)

    # Assert
    assert len(actual) == 4
    
    for i, act in enumerate(actual):
        assert isinstance(act, TileMetadata)
        assert act.tile_id == tiles[i]["tile_id"]
        assert act.positive_ratio == tiles[i]["positive_ratio"]