"""Programs 021-040: common string-processing exercises."""

import re
from collections import Counter


def uppercase_text(text):
    return text.upper()


def lowercase_text(text):
    return text.lower()


def count_characters(text):
    return len(text)


def count_vowels(text):
    return sum(character.casefold() in "aeiou" for character in text)


def remove_vowels(text):
    return "".join(character for character in text if character.casefold() not in "aeiou")


def character_frequency(text):
    return dict(Counter(text))


def first_non_repeating_character(text):
    counts = Counter(text)
    return next((character for character in text if counts[character] == 1), None)


def remove_duplicate_characters(text):
    return "".join(dict.fromkeys(text))


def reverse_words(text):
    return " ".join(text.split()[::-1])


def count_words(text):
    return len(text.split())


def title_case(text):
    return text.title()


def are_anagrams(first, second):
    normalize = lambda value: sorted(char.casefold() for char in value if char.isalnum())
    return normalize(first) == normalize(second)


def is_pangram(text):
    return set("abcdefghijklmnopqrstuvwxyz").issubset(set(text.casefold()))


def longest_word(text):
    words = re.findall(r"\b[\w'-]+\b", text)
    return max(words, key=len, default="")


def count_substring(text, substring):
    if not substring:
        raise ValueError("substring must not be empty")
    return text.count(substring)


def replace_spaces(text, replacement="-"):
    return replacement.join(text.split())


def longest_common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def run_length_encode(text):
    if not text:
        return ""
    pieces = []
    run_char, run_length = text[0], 1
    for character in text[1:]:
        if character == run_char:
            run_length += 1
        else:
            pieces.append(f"{run_char}{run_length}")
            run_char, run_length = character, 1
    pieces.append(f"{run_char}{run_length}")
    return "".join(pieces)


def looks_like_email(address):
    """Perform a basic format check only; this does not validate email delivery."""
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", address))


def camel_to_snake(text):
    first_pass = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", text)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", first_pass).lower()


EXAMPLES = [
    ("021 Uppercase", uppercase_text, ("Hello Python",)),
    ("022 Lowercase", lowercase_text, ("Hello Python",)),
    ("023 Character count", count_characters, ("Python",)),
    ("024 Count vowels", count_vowels, ("Automation",)),
    ("025 Remove vowels", remove_vowels, ("Automation",)),
    ("026 Character frequency", character_frequency, ("banana",)),
    ("027 First non-repeating character", first_non_repeating_character, ("swiss",)),
    ("028 Remove duplicate characters", remove_duplicate_characters, ("mississippi",)),
    ("029 Reverse word order", reverse_words, ("Python makes learning fun",)),
    ("030 Count words", count_words, ("Count the words in this sentence",)),
    ("031 Title case", title_case, ("a journey through python",)),
    ("032 Anagram check", are_anagrams, ("Dormitory", "Dirty room!")),
    ("033 Pangram check", is_pangram, ("The quick brown fox jumps over the lazy dog",)),
    ("034 Longest word", longest_word, ("Python programming is enjoyable",)),
    ("035 Count substring", count_substring, ("one fish two fish", "fish")),
    ("036 Replace spaces", replace_spaces, ("learn Python every day", "_")),
    ("037 Longest common prefix", longest_common_prefix, (["flower", "flow", "flight"],)),
    ("038 Run-length encoding", run_length_encode, ("aaabbc",)),
    ("039 Basic email format", looks_like_email, ("learner@example.com",)),
    ("040 Camel case to snake case", camel_to_snake, ("PlaywrightPageObject",)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
