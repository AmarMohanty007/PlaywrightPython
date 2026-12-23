"""Programs 141-160: safe file handling, exceptions, dates, and stdlib utilities."""

import base64
import csv
import hashlib
import io
import json
import re
import tempfile
import uuid
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse


def write_then_read_text(text):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "example.txt"
        path.write_text(text, encoding="utf-8")
        return path.read_text(encoding="utf-8")


def count_text_lines(text):
    return len(text.splitlines())


def copy_text_safely(text):
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "source.txt"
        destination = Path(directory) / "copy.txt"
        source.write_text(text, encoding="utf-8")
        destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
        return destination.read_text(encoding="utf-8")


def json_round_trip(value):
    return json.loads(json.dumps(value))


def read_csv_text(csv_text):
    return list(csv.DictReader(io.StringIO(csv_text)))


def path_details(path_text):
    path = Path(path_text)
    return {"name": path.name, "stem": path.stem, "suffix": path.suffix}


def safe_divide(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        return "cannot divide by zero"


def parse_integer(text):
    try:
        return True, int(text)
    except ValueError:
        return False, None


def password_meets_basic_rules(password):
    return len(password) >= 8 and any(char.islower() for char in password) and any(char.isupper() for char in password) and any(char.isdigit() for char in password)


def days_between(first_iso_date, second_iso_date):
    first, second = date.fromisoformat(first_iso_date), date.fromisoformat(second_iso_date)
    return abs((second - first).days)


def format_datetime(iso_datetime):
    parsed = datetime.fromisoformat(iso_datetime)
    return parsed.strftime("%A, %d %B %Y at %H:%M")


def weekday_for_date(iso_date):
    return date.fromisoformat(iso_date).strftime("%A")


def days_until(target_iso_date, today_iso_date):
    target, today = date.fromisoformat(target_iso_date), date.fromisoformat(today_iso_date)
    return (target - today).days


def parse_url(url):
    parsed = urlparse(url)
    return {"scheme": parsed.scheme, "host": parsed.netloc, "path": parsed.path, "query": parse_qs(parsed.query)}


def encode_query_parameters(parameters):
    return urlencode(parameters, doseq=True)


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def deterministic_uuid(name):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, name))


def base64_round_trip(text):
    encoded = base64.b64encode(text.encode("utf-8")).decode("ascii")
    decoded = base64.b64decode(encoded).decode("utf-8")
    return encoded, decoded


def text_statistics(text):
    words = re.findall(r"\b\w+\b", text)
    return {"characters": len(text), "words": len(words), "lines": len(text.splitlines())}


def remove_blank_lines(text):
    return "\n".join(line for line in text.splitlines() if line.strip())


EXAMPLES = [
    ("141 Write and read a temporary text file", write_then_read_text, ("Hello from a temporary file",)),
    ("142 Count lines", count_text_lines, ("first\nsecond\nthird",)),
    ("143 Copy text using temporary files", copy_text_safely, ("A safe copy example",)),
    ("144 JSON serialize and deserialize", json_round_trip, ({"name": "Rae", "scores": [88, 92]},)),
    ("145 Read CSV text", read_csv_text, ("name,city\nAri,Oslo\nBea,Rome",)),
    ("146 Inspect a path", path_details, ("reports/result.html",)),
    ("147 Handle division by zero", safe_divide, (10, 0)),
    ("148 Parse integer safely", parse_integer, ("42",)),
    ("149 Check basic password rules", password_meets_basic_rules, ("LearnPython7",)),
    ("150 Days between dates", days_between, ("2026-01-01", "2026-01-31")),
    ("151 Format ISO datetime", format_datetime, ("2026-12-22T14:30:00",)),
    ("152 Find weekday", weekday_for_date, ("2026-12-22",)),
    ("153 Days until a target date", days_until, ("2027-01-01", "2026-12-22")),
    ("154 Parse URL components", parse_url, ("https://example.com/search?q=python&page=2",)),
    ("155 Encode URL query parameters", encode_query_parameters, ({"q": "python basics", "page": 2},)),
    ("156 SHA-256 text digest", sha256_text, ("hello",)),
    ("157 Deterministic UUID", deterministic_uuid, ("example.com",)),
    ("158 Base64 encode and decode", base64_round_trip, ("Python",)),
    ("159 Text statistics", text_statistics, ("Python is fun.\nPractice daily.",)),
    ("160 Remove blank lines", remove_blank_lines, ("one\n  \ntwo\n\nthree",)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
