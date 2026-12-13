import json
import pytest
from src.tile_loader import load_tiles

@pytest.mark.parametrize("tiles",
        [
            [
        {"tile_id": "T01", "positive_ratio": 0.12},
        {"tile_id": "T02", "positive_ratio": 0.00},
        {"tile_id": "T03", "positive_ratio": 0.03},
            ],
            [],
        ],
    )

def test_load_tiles_valid_json(tmp_path, tiles):
    # Arrange
    file_path = tmp_path / "tiles.json"
    serialized = json.dumps(tiles)
    file_path.write_text(serialized, encoding="utf-8")
    # Act
    actual = load_tiles(file_path)
    # Assert
    assert actual == tiles


def test_load_tiles_missing_file(tmp_path):
    # Arrange
    file_path = tmp_path / "tiles.json"
    # Act & Assert
    with pytest.raises(FileNotFoundError):
        load_tiles(file_path)


def test_load_tiles_invalid_json(tmp_path):
    # Arrange
    file_path = tmp_path / "tiles.json"
    invalid_content = "[10, 20, 30"
    file_path.write_text(invalid_content, encoding="utf-8")
    # Act & Assert
    with pytest.raises(json.JSONDecodeError):
        load_tiles(file_path)


@pytest.mark.parametrize(
    "tiles, expected_message",
    [
        # Scenario 1
        [{"tile_id": "T01"}, 'Expected a list of tiles.'],
        # Scenario 2
        [[10, 20, 30], 'Each tile must be a dictionary.'],
        # Scenario 3
        [[{"positive_ratio": 0.12}], 'Missing tile_id.'],
        # Scenario 4
        [[{"tile_id": "T01"}], 'Missing positive_ratio.']
    ],
)
def test_load_tiles_invalid_structure(
    tmp_path, tiles, expected_message
):
    # Arrange
    file_path = tmp_path / "tiles.json"
    serialized = json.dumps(tiles)
    file_path.write_text(serialized, encoding="utf-8")
    # Act & Assert
    with pytest.raises(
        ValueError,
        match= expected_message
        ):
        load_tiles(file_path)