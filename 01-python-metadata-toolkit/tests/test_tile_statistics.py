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


# def test_summarize_tiles_invalid_negative_ratio() -> None:
#     tiles = [
#         {"tile_id": "T01", "positive_ratio": 0.12},
#         {"tile_id": "T02", "positive_ratio": -0.15},
#         {"tile_id": "T03", "positive_ratio": 0.08},
#     ]

#     with pytest.raises(
#         ValueError, 
#         match="positive_ratio must be between 0 and 1"
#         ):
#         summarize_tiles(tiles)


# def test_summarize_tiles_invalid_upper_ratio() ->None:
#     tiles = [
#         {"tile_id": "T01", "positive_ratio": 0.12},
#         {"tile_id": "T02", "positive_ratio": 1.15},
#         {"tile_id": "T03", "positive_ratio": 0.08},
#     ]

#     with pytest.raises(
#         ValueError,
#         match= "positive_ratio must be between 0 and 1"
#         ):
#         summarize_tiles(tiles)

    
@pytest.mark.parametrize("invalid_ratio", [-0.15, 1.15])
def test_summarize_tiles_invalid_ratio(
    invalid_ratio: float,):
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.12},
        {"tile_id": "T02", "positive_ratio": invalid_ratio},
        {"tile_id": "T03", "positive_ratio": 0.08},
    ]

    with pytest.raises(
        ValueError,
        match= "positive_ratio must be between 0 and 1"
        ):
        summarize_tiles(tiles)


@pytest.mark.parametrize(
        "ratio, expected_positive, expected_negative, expected_above_threshold",
        [
            (0.0, 0, 1, 0),
            (0.049, 1, 0, 0),
            (0.050, 1, 0, 1),
            (0.051, 1, 0, 1),
            (1.000, 1, 0, 1)
            ]
        )
def test_summarize_tiles_boundary_values(
    ratio, expected_positive, expected_negative, expected_above_threshold
    ):
    tiles = [
        {"tile_id": "T01", "positive_ratio": ratio},
    ]
    # Act
    actual = summarize_tiles(tiles)
    # Assert
    assert actual["total"] == 1
    assert actual["positive"] == expected_positive
    assert actual["negative"] == expected_negative
    assert actual["above_threshold"] == expected_above_threshold
    assert actual["mean_positive_ratio"] == pytest.approx(ratio)


@pytest.mark.parametrize(
        "threshold, expected_above_threshold",
        [
            (0.05, 3),
            (0.10, 2),
            (0.15, 1),
            (0.20, 1),
            ]
        )

def test_summarize_tiles_custom_threshold(
    threshold: float,
    expected_above_threshold: int,
    ) -> None:
    tiles = [
        {"tile_id": "T01", "positive_ratio": 0.00},
        {"tile_id": "T02", "positive_ratio": 0.03},
        {"tile_id": "T03", "positive_ratio": 0.05},
        {"tile_id": "T04", "positive_ratio": 0.10},
        {"tile_id": "T05", "positive_ratio": 0.20},
    ]
    # Act
    actual = summarize_tiles(tiles, threshold=threshold)
    # Assert
    assert actual["total"] == 5
    assert actual["positive"] == 4
    assert actual["negative"] == 1
    assert actual["above_threshold"] == expected_above_threshold
    assert actual["mean_positive_ratio"] == pytest.approx(0.076)