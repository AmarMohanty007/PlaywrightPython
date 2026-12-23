"""Programs 161-180: generators, decorators, functional tools, and collections."""

import bisect
import heapq
import itertools
import re
from collections import Counter, deque
from functools import lru_cache, reduce, wraps
from operator import mul


def squares_generator(limit):
    return (number * number for number in range(limit))


def fibonacci_generator(count):
    def generate():
        first, second = 0, 1
        for _ in range(count):
            yield first
            first, second = second, first + second
    return generate()


def flatten_generator(groups):
    return (item for group in groups for item in group)


def decorator_demo(values):
    calls = []

    def record_calls(function):
        @wraps(function)
        def wrapper(value):
            calls.append(value)
            return function(value)
        return wrapper

    @record_calls
    def double(value):
        return value * 2

    outputs = [double(value) for value in values]
    return outputs, len(calls)


@lru_cache(maxsize=None)
def _cached_fibonacci(index):
    if index < 2:
        return index
    return _cached_fibonacci(index - 1) + _cached_fibonacci(index - 2)


def memoized_fibonacci(index):
    if index < 0:
        raise ValueError("index must be non-negative")
    return _cached_fibonacci(index)


def product_with_reduce(values):
    return reduce(mul, values, 1)


def uppercase_with_map(words):
    return list(map(str.upper, words))


def filter_positive(values):
    return list(filter(lambda value: value > 0, values))


def group_words_by_length(words):
    ordered = sorted(words, key=len)
    return {length: list(group) for length, group in itertools.groupby(ordered, key=len)}


def cartesian_pairs(first, second):
    return list(itertools.product(first, second))


def unique_permutations(values):
    return sorted(set(itertools.permutations(values)))


def combinations_of(values, size):
    return list(itertools.combinations(values, size))


def most_common_words(text, count=3):
    words = re.findall(r"[\w']+", text.casefold())
    return Counter(words).most_common(count)


def rotate_deque(values, steps):
    items = deque(values)
    items.rotate(steps)
    return list(items)


def kth_largest(values, k):
    if not 1 <= k <= len(values):
        raise ValueError("k must be between 1 and the number of values")
    return heapq.nlargest(k, values)[-1]


def insert_sorted(values, value):
    result = values[:]
    bisect.insort(result, value)
    return result


def extract_emails(text):
    return re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)


def extract_integers(text):
    return [int(match) for match in re.findall(r"(?<!\w)[+-]?\d+", text)]


def normalize_whitespace(text):
    return " ".join(text.split())


def make_slug(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")
    return slug


EXAMPLES = [
    ("161 Squares generator", lambda n: list(squares_generator(n)), (6,)),
    ("162 Fibonacci generator", lambda n: list(fibonacci_generator(n)), (10,)),
    ("163 Flatten with a generator", lambda groups: list(flatten_generator(groups)), ([[1, 2], [3, 4]],)),
    ("164 Decorator counts function calls", decorator_demo, ([2, 5, 8],)),
    ("165 Memoized Fibonacci", memoized_fibonacci, (30,)),
    ("166 Product with reduce", product_with_reduce, ([2, 3, 4, 5],)),
    ("167 Uppercase with map", uppercase_with_map, (["python", "playwright"],)),
    ("168 Filter positive values", filter_positive, ([-3, 0, 2, 7, -1],)),
    ("169 Group words by length", group_words_by_length, (["pear", "fig", "plum", "kiwi"],)),
    ("170 Cartesian product", cartesian_pairs, (["S", "M"], ["red", "blue"])),
    ("171 Unique permutations", unique_permutations, ([1, 1, 2],)),
    ("172 Combinations", combinations_of, (["a", "b", "c", "d"], 2)),
    ("173 Most common words", most_common_words, ("tea coffee tea water coffee tea", 2)),
    ("174 Rotate deque", rotate_deque, ([1, 2, 3, 4], 1)),
    ("175 Kth largest value", kth_largest, ([7, 10, 4, 3, 20, 15], 3)),
    ("176 Insert into sorted list", insert_sorted, ([1, 3, 5, 7], 4)),
    ("177 Extract email addresses", extract_emails, ("Contact a@example.com or b.test@example.org",)),
    ("178 Extract integers", extract_integers, ("Items: 12, -4 and +9",)),
    ("179 Normalize whitespace", normalize_whitespace, ("Python   is\n easy\t to learn",)),
    ("180 Create URL-style slug", make_slug, ("Python: Lists & Dictionaries!",)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
