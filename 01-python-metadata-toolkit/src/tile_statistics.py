tiles = [
    {"id": "T01", "positive_ratio": 0.12},
    {"id": "T02", "positive_ratio": 0.00},
    {"id": "T03", "positive_ratio": 0.03},
    {"id": "T04", "positive_ratio": 0.18},
    {"id": "T05", "positive_ratio": 0.00},
]

def summarize_tiles(
    tiles: list[dict],
    threshold: float = 0.05
) -> dict:
    ans ={
        "total": 0,
        "positive": 0,
        "negative": 0,
        "above_threshold": 0,
        "mean_positive_ratio": 0.0
    }
    # ans.update({"total": len(tiles)})
    ans["total"] = len(tiles)

    positive = 0
    negative = 0
    above_threshold = 0
    pos_val = 0
    for tile in tiles:
        #pos = list(tile.values())[-1]
        pos = tile["positive_ratio"]
        if pos > 0:
            positive +=1
            # pos_val.append(pos)
            pos_val += pos
        if pos == 0:
            negative +=1
        if pos >= threshold:
            above_threshold +=1
        
        # print(pos)
    # print(pos_val)
    ans["positive"] = positive
    ans["negative"] = negative
    ans["above_threshold"] = above_threshold
    if len(tiles) > 0:
        ans["mean_positive_ratio"] = pos_val/len(tiles)
    else:
        ans["mean_positive_ratio"] = None

    # print(ans)
    return ans
#
summarize_tiles(tiles)
result = summarize_tiles(tiles)
print(result)

#result = summarize_tiles([])
#print(result)

"==============="
# {
#     "total": 5,
#     "positive": 3,
#     "negative": 2,
#     "above_threshold": 2,
#     "mean_positive_ratio": 0.066
# }