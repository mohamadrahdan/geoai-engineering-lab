from dataclasses import dataclass

@dataclass
class TileMetadata:
    tile_id: str
    positive_ratio: float

    def is_positive(self) -> bool:
        return self.positive_ratio > 0
    
    def is_above_threshold(self, threshold: float = 0.05) -> bool:
        return self.positive_ratio >= threshold

tile1 = TileMetadata("T01", 0.12)

print(tile1.is_above_threshold())
print(tile1.is_above_threshold(0.20))