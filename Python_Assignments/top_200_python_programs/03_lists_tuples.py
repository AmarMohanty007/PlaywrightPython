"""Programs 041-060: list and tuple operations."""


def list_sum(values):
    return sum(values)


def list_average(values):
    if not values:
        raise ValueError("cannot average an empty list")
    return sum(values) / len(values)


def list_min_max(values):
    if not values:
        raise ValueError("list must not be empty")
    return min(values), max(values)


def unique_in_order(values):
    return list(dict.fromkeys(values))


def second_largest(values):
    distinct = sorted(set(values))
    if len(distinct) < 2:
        raise ValueError("at least two distinct values are required")
    return distinct[-2]


def reverse_list(values):
    return values[::-1]


def rotate_right(values, steps):
    if not values:
        return []
    steps %= len(values)
    return values[-steps:] + values[:-steps] if steps else values[:]


def chunk_list(values, size):
    if size <= 0:
        raise ValueError("chunk size must be positive")
    return [values[index:index + size] for index in range(0, len(values), size)]


def flatten_one_level(values):
    return [item for group in values for item in group]


def merge_sorted(first, second):
    result = []
    left = right = 0
    while left < len(first) and right < len(second):
        if first[left] <= second[right]:
            result.append(first[left])
            left += 1
        else:
            result.append(second[right])
            right += 1
    return result + first[left:] + second[right:]


def common_values(first, second):
    second_set = set(second)
    return list(dict.fromkeys(value for value in first if value in second_set))


def symmetric_difference(first, second):
    return sorted(set(first) ^ set(second))


def value_frequencies(values):
    frequencies = {}
    for value in values:
        frequencies[value] = frequencies.get(value, 0) + 1
    return frequencies


def cumulative_sums(values):
    total = 0
    result = []
    for value in values:
        total += value
        result.append(total)
    return result


def pairs_with_sum(values, target):
    pairs = []
    for left in range(len(values)):
        for right in range(left + 1, len(values)):
            if values[left] + values[right] == target:
                pairs.append((values[left], values[right]))
    return pairs


def move_zeros_to_end(values):
    return [value for value in values if value != 0] + [0] * values.count(0)


def maximum_subarray_sum(values):
    if not values:
        raise ValueError("values must not be empty")
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def transpose_matrix(matrix):
    if matrix and any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("matrix rows must have equal lengths")
    return [list(column) for column in zip(*matrix)]


def add_matrices(first, second):
    if len(first) != len(second) or any(len(a) != len(b) for a, b in zip(first, second)):
        raise ValueError("matrices must have matching dimensions")
    return [[a + b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(first, second)]


def tuple_to_list(values):
    return list(values)


def unpack_coordinates(point):
    x, y = point
    return {"x": x, "y": y}


EXAMPLES = [
    ("041 Sum list", list_sum, ([3, 7, 2, 8],)),
    ("042 Average list", list_average, ([2, 4, 6, 8],)),
    ("043 Minimum and maximum", list_min_max, ([9, -2, 14, 3],)),
    ("044 Remove duplicates, keep order", unique_in_order, ([1, 2, 1, 3, 2],)),
    ("045 Second-largest distinct value", second_largest, ([4, 1, 9, 9, 7],)),
    ("046 Reverse a list", reverse_list, ([1, 2, 3, 4],)),
    ("047 Rotate list right", rotate_right, ([1, 2, 3, 4, 5], 2)),
    ("048 Split list into chunks", chunk_list, ([1, 2, 3, 4, 5], 2)),
    ("049 Flatten one level", flatten_one_level, ([[1, 2], [3], [4, 5]],)),
    ("050 Merge sorted lists", merge_sorted, ([1, 4, 7], [2, 3, 8])),
    ("051 Common values", common_values, ([1, 2, 2, 3], [2, 3, 4])),
    ("052 Symmetric difference", symmetric_difference, ([1, 2, 3], [3, 4, 5])),
    ("053 Value frequencies", value_frequencies, (["a", "b", "a", "c", "b", "a"],)),
    ("054 Cumulative sums", cumulative_sums, ([2, 5, 1, 3],)),
    ("055 Pairs with target sum", pairs_with_sum, ([1, 4, 2, 3, 5], 6)),
    ("056 Move zeros to end", move_zeros_to_end, ([0, 1, 0, 3, 12],)),
    ("057 Maximum subarray sum", maximum_subarray_sum, ([-2, 1, -3, 4, -1, 2, 1, -5, 4],)),
    ("058 Transpose matrix", transpose_matrix, ([[1, 2, 3], [4, 5, 6]],)),
    ("059 Add matrices", add_matrices, ([[1, 2], [3, 4]], [[5, 6], [7, 8]])),
    ("060 Tuple to list and unpack point", unpack_coordinates, ((12, 25),)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
