def deleteProducts(ids, m):
    # Write your code here
    freqDict = {}
    for id in ids:
        if id in freqDict:
            freqDict[id] += 1
        else:
            freqDict[id] = 1

    freqArr = freqDict.items()
    sortedFreqDict = sorted(freqArr, key=lambda item: item[1])

    residualArr = sortedFreqDict[:]
    residual = m
    for item in sortedFreqDict:
        residual -= item[1]
        if residual >= 0:
            residualArr.remove(item)
        else:
            break

    return len(residualArr)


EXAMPLE_TEST_CASES = [
    {
        "name": "example_1",
        "ids": [1, 1, 1, 2, 2, 3],
        "m": 2,
        "expected": 2,
        "description": "Example 1 from README",
    },
    {
        "name": "example_2",
        "ids": [1, 2, 3, 1, 2, 2],
        "m": 3,
        "expected": 1,
        "description": "Example 2 from README",
    },
    {
        "name": "single_item",
        "ids": [1],
        "m": 0,
        "expected": 1,
        "description": "Single item, no removals",
    },
    {
        "name": "single_item_remove",
        "ids": [1],
        "m": 1,
        "expected": 0,
        "description": "Single item, remove it",
    },
    {
        "name": "all_same_ids",
        "ids": [5, 5, 5, 5, 5],
        "m": 3,
        "expected": 1,
        "description": "All items have same ID",
    },
    {
        "name": "all_distinct_ids",
        "ids": [1, 2, 3, 4, 5],
        "m": 0,
        "expected": 5,
        "description": "All distinct IDs, no removals",
    },
    {
        "name": "all_distinct_ids_remove_all",
        "ids": [1, 2, 3, 4, 5],
        "m": 5,
        "expected": 0,
        "description": "All distinct IDs, remove all items",
    },
    {
        "name": "remove_all_of_one_type",
        "ids": [1, 1, 2, 2, 3, 3],
        "m": 2,
        "expected": 2,
        "description": "Remove all items of one type",
    },
    {
        "name": "large_m_value",
        "ids": [1, 2, 3, 4, 5],
        "m": 100,
        "expected": 0,
        "description": "m larger than total items",
    },
]
