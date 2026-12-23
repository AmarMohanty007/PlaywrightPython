"""Programs 081-100: classic searching, sorting, and algorithm exercises."""


def linear_search(values, target):
    return next((index for index, value in enumerate(values) if value == target), -1)


def binary_search(sorted_values, target):
    low, high = 0, len(sorted_values) - 1
    while low <= high:
        middle = (low + high) // 2
        if sorted_values[middle] == target:
            return middle
        if sorted_values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def bubble_sort(values):
    result = values[:]
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(values):
    result = values[:]
    for start in range(len(result)):
        smallest = min(range(start, len(result)), key=result.__getitem__)
        result[start], result[smallest] = result[smallest], result[start]
    return result


def insertion_sort(values):
    result = values[:]
    for index in range(1, len(result)):
        item = result[index]
        position = index - 1
        while position >= 0 and result[position] > item:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = item
    return result


def merge_sort(values):
    if len(values) < 2:
        return values[:]
    middle = len(values) // 2
    left, right = merge_sort(values[:middle]), merge_sort(values[middle:])
    merged = []
    while left and right:
        merged.append(left.pop(0) if left[0] <= right[0] else right.pop(0))
    return merged + left + right


def quick_sort(values):
    if len(values) < 2:
        return values[:]
    pivot = values[len(values) // 2]
    lower = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    upper = [value for value in values if value > pivot]
    return quick_sort(lower) + equal + quick_sort(upper)


def is_sorted(values):
    return all(values[index] <= values[index + 1] for index in range(len(values) - 1))


def find_missing_zero_to_n(values):
    """Find the missing item from a permutation of integers 0 through n."""
    n = len(values)
    return n * (n + 1) // 2 - sum(values)


def find_duplicates(values):
    seen, duplicates = set(), []
    for value in values:
        if value in seen and value not in duplicates:
            duplicates.append(value)
        seen.add(value)
    return duplicates


def first_duplicate(values):
    seen = set()
    for value in values:
        if value in seen:
            return value
        seen.add(value)
    return None


def remove_value(values, target):
    return [value for value in values if value != target]


def insertion_index(sorted_values, target):
    low, high = 0, len(sorted_values)
    while low < high:
        middle = (low + high) // 2
        if sorted_values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


def counting_sort(values):
    if not values:
        return []
    minimum, maximum = min(values), max(values)
    counts = [0] * (maximum - minimum + 1)
    for value in values:
        counts[value - minimum] += 1
    return [value + minimum for offset, count in enumerate(counts) for value in [offset] * count]


def merge_intervals(intervals):
    if not intervals:
        return []
    ordered = sorted((start, end) for start, end in intervals)
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [tuple(interval) for interval in merged]


def has_balanced_brackets(text):
    opening = {"(": ")", "[": "]", "{": "}"}
    stack = []
    for character in text:
        if character in opening:
            stack.append(opening[character])
        elif character in opening.values():
            if not stack or stack.pop() != character:
                return False
    return not stack


def decimal_to_binary(number):
    if number < 0:
        return "-" + format(-number, "b")
    return format(number, "b")


def binary_to_decimal(binary_text):
    return int(binary_text, 2)


def decimal_to_base(number, base):
    """Convert an integer to a base from 2 through 36."""
    if not 2 <= base <= 36:
        raise ValueError("base must be between 2 and 36")
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if number == 0:
        return "0"
    sign = "-" if number < 0 else ""
    number = abs(number)
    output = ""
    while number:
        number, remainder = divmod(number, base)
        output = digits[remainder] + output
    return sign + output


def roman_to_integer(roman):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = previous = 0
    for character in reversed(roman.upper()):
        current = values[character]
        total += -current if current < previous else current
        previous = current
    return total


EXAMPLES = [
    ("081 Linear search", linear_search, ([4, 8, 15, 16, 23, 42], 16)),
    ("082 Binary search", binary_search, ([1, 3, 5, 7, 9, 11], 7)),
    ("083 Bubble sort", bubble_sort, ([5, 1, 4, 2, 8],)),
    ("084 Selection sort", selection_sort, ([29, 10, 14, 37, 13],)),
    ("085 Insertion sort", insertion_sort, ([9, 5, 1, 4, 3],)),
    ("086 Merge sort", merge_sort, ([38, 27, 43, 3, 9, 82, 10],)),
    ("087 Quick sort", quick_sort, ([10, 7, 8, 9, 1, 5],)),
    ("088 Check whether sorted", is_sorted, ([1, 2, 2, 5],)),
    ("089 Find missing number from 0..n", find_missing_zero_to_n, ([3, 0, 1],)),
    ("090 Find duplicate values", find_duplicates, ([1, 3, 2, 3, 4, 1, 1],)),
    ("091 First duplicate", first_duplicate, ([5, 1, 3, 4, 3, 5],)),
    ("092 Remove target value", remove_value, ([1, 2, 3, 2, 4], 2)),
    ("093 Binary-search insertion index", insertion_index, ([1, 3, 5, 7], 4)),
    ("094 Counting sort", counting_sort, ([4, -2, 0, 3, -2, 1],)),
    ("095 Merge overlapping intervals", merge_intervals, ([(1, 3), (2, 6), (8, 10), (9, 12)],)),
    ("096 Balanced brackets", has_balanced_brackets, ("{[()]}",)),
    ("097 Decimal to binary", decimal_to_binary, (42,)),
    ("098 Binary to decimal", binary_to_decimal, ("101010",)),
    ("099 Decimal to arbitrary base", decimal_to_base, (255, 16)),
    ("100 Roman numeral to integer", roman_to_integer, ("MCMXCIV",)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
