"""Programs 061-080: dictionaries, sets, and frequency/grouping patterns."""

import re
from collections import Counter


def invert_dictionary(mapping):
    inverted = {}
    for key, value in mapping.items():
        inverted.setdefault(value, []).append(key)
    return inverted


def merge_dictionaries(first, second):
    return {**first, **second}


def sort_dictionary_by_value(mapping, reverse=False):
    return dict(sorted(mapping.items(), key=lambda item: item[1], reverse=reverse))


def filter_dictionary_by_value(mapping, minimum):
    return {key: value for key, value in mapping.items() if value >= minimum}


def word_frequency(text):
    words = re.findall(r"[\w']+", text.casefold())
    return dict(Counter(words))


def group_words_by_first_letter(words):
    groups = {}
    for word in words:
        if word:
            groups.setdefault(word[0].casefold(), []).append(word)
    return groups


def square_dictionary(numbers):
    return {number: number ** 2 for number in numbers}


def get_or_default(mapping, key, default=None):
    return mapping.get(key, default)


def flatten_dictionary(mapping, parent_key="", separator="."):
    flattened = {}
    for key, value in mapping.items():
        joined_key = f"{parent_key}{separator}{key}" if parent_key else str(key)
        if isinstance(value, dict):
            flattened.update(flatten_dictionary(value, joined_key, separator))
        else:
            flattened[joined_key] = value
    return flattened


def remove_dictionary_keys(mapping, keys):
    excluded = set(keys)
    return {key: value for key, value in mapping.items() if key not in excluded}


def item_with_largest_value(mapping):
    if not mapping:
        raise ValueError("mapping must not be empty")
    return max(mapping.items(), key=lambda item: item[1])


def sort_dictionary_by_key(mapping):
    return dict(sorted(mapping.items()))


def set_union(first, second):
    return set(first) | set(second)


def set_intersection(first, second):
    return set(first) & set(second)


def set_difference(first, second):
    return set(first) - set(second)


def is_subset(first, second):
    return set(first).issubset(second)


def unique_words(text):
    return sorted(set(re.findall(r"[\w']+", text.casefold())))


def shared_characters(first, second):
    return sorted(set(first) & set(second))


def count_unique_values(mapping):
    return len(set(mapping.values()))


def merge_frequency_maps(first, second):
    combined = Counter(first)
    combined.update(second)
    return dict(combined)


EXAMPLES = [
    ("061 Invert dictionary, preserving duplicate values", invert_dictionary, ({"a": 1, "b": 2, "c": 1},)),
    ("062 Merge dictionaries", merge_dictionaries, ({"name": "Ava", "age": 20}, {"age": 21, "city": "Lima"})),
    ("063 Sort dictionary by value", sort_dictionary_by_value, ({"pear": 3, "apple": 5, "plum": 2},)),
    ("064 Filter dictionary by minimum value", filter_dictionary_by_value, ({"A": 82, "B": 67, "C": 91}, 75)),
    ("065 Word frequency", word_frequency, ("Red blue red green blue red",)),
    ("066 Group words by first letter", group_words_by_first_letter, (["apple", "avocado", "berry", "banana"],)),
    ("067 Dictionary of squares", square_dictionary, ([1, 2, 3, 4],)),
    ("068 Safe dictionary lookup", get_or_default, ({"language": "Python"}, "version", "unknown")),
    ("069 Flatten nested dictionary", flatten_dictionary, ({"user": {"name": "Mina", "address": {"city": "Oslo"}}},)),
    ("070 Remove selected dictionary keys", remove_dictionary_keys, ({"a": 1, "b": 2, "c": 3}, ["b"])),
    ("071 Dictionary item with largest value", item_with_largest_value, ({"math": 88, "science": 94, "art": 79},)),
    ("072 Sort dictionary by key", sort_dictionary_by_key, ({"c": 3, "a": 1, "b": 2},)),
    ("073 Set union", set_union, ({1, 2, 3}, {3, 4, 5})),
    ("074 Set intersection", set_intersection, ({1, 2, 3}, {2, 3, 4})),
    ("075 Set difference", set_difference, ({1, 2, 3}, {2, 4})),
    ("076 Check subset", is_subset, ({2, 3}, {1, 2, 3, 4})),
    ("077 Unique words", unique_words, ("Python is fun; Python is useful!",)),
    ("078 Shared characters", shared_characters, ("python", "typhoon")),
    ("079 Count unique dictionary values", count_unique_values, ({"a": 1, "b": 1, "c": 2},)),
    ("080 Merge frequency maps", merge_frequency_maps, ({"red": 2, "blue": 1}, {"red": 3, "green": 2})),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
