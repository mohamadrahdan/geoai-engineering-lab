import pytest
from src.tile_pipeline import process_tiles
import json

def test_process_tiles(tmp_path):
    # Arrange
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.12},
        {"tile_id": "T02", "positive_ratio": 0.00},
        {"tile_id": "T03", "positive_ratio": 0.03},
    ]
    file_path_input = tmp_path / "tiles_in.json"
    file_path_output = tmp_path / "tiles_out.json"
    serialized = json.dumps(tiles)
    file_path_input.write_text(serialized, encoding="utf-8")
    # Act
    actual = process_tiles(file_path_input, file_path_output, threshold=0.15)
    # Assert
    assert file_path_output.exists()
    content = file_path_output.read_text(encoding="utf-8")
    restored_statistics = json.loads(content)
    assert actual == restored_statistics
    assert actual["total"] == 3
    assert actual["positive"] == 2
    assert actual["negative"] == 1
    assert actual["above_threshold"] == 0
    assert actual["mean_positive_ratio"] == pytest.approx(0.05)