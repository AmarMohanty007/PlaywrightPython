"""Programs 181-200: practical mini-problems and small reusable utilities."""

import csv
import io
import math
from collections import defaultdict, deque


def calculator(first, operator, second):
    operations = {"+": lambda: first + second, "-": lambda: first - second,
                  "*": lambda: first * second, "/": lambda: first / second,
                  "//": lambda: first // second, "%": lambda: first % second,
                  "**": lambda: first ** second}
    if operator not in operations:
        raise ValueError("unsupported operator")
    if operator in {"/", "//", "%"} and second == 0:
        raise ZeroDivisionError("division by zero")
    return operations[operator]()


def letter_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("score must be from 0 through 100")
    return "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D" if score >= 60 else "F"


def bmi_details(weight_kg, height_m):
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("weight and height must be positive")
    bmi = weight_kg / height_m ** 2
    category = "underweight" if bmi < 18.5 else "normal" if bmi < 25 else "overweight" if bmi < 30 else "obese"
    return round(bmi, 2), category


def split_bill(amount, tip_percent, people):
    if amount < 0 or tip_percent < 0 or people <= 0:
        raise ValueError("amount and tip must be non-negative; people must be positive")
    return round(amount * (1 + tip_percent / 100) / people, 2)


def is_valid_luhn(number_text):
    digits = [int(character) for character in number_text if character.isdigit()]
    if len(digits) != len(number_text) or len(digits) < 2:
        return False
    checksum = 0
    for index, digit in enumerate(reversed(digits)):
        if index % 2:
            digit *= 2
            if digit > 9:
                digit -= 9
        checksum += digit
    return checksum % 10 == 0


def is_valid_isbn10(isbn):
    compact = isbn.replace("-", "").replace(" ", "").upper()
    if len(compact) != 10 or not compact[:9].isdigit() or not (compact[9].isdigit() or compact[9] == "X"):
        return False
    digits = [int(digit) for digit in compact[:9]] + [10 if compact[9] == "X" else int(compact[9])]
    return sum((10 - index) * digit for index, digit in enumerate(digits)) % 11 == 0


def tic_tac_toe_winner(board):
    if len(board) != 3 or any(len(row) != 3 for row in board):
        raise ValueError("board must be 3 by 3")
    lines = list(board) + [[board[row][column] for row in range(3)] for column in range(3)]
    lines += [[board[index][index] for index in range(3)], [board[index][2 - index] for index in range(3)]]
    for line in lines:
        if line[0] in {"X", "O"} and line.count(line[0]) == 3:
            return line[0]
    return None


def make_change(amount, denominations=(25, 10, 5, 1)):
    if amount < 0 or any(coin <= 0 for coin in denominations):
        raise ValueError("amount must be non-negative and coins must be positive")
    remaining, change = amount, []
    for coin in sorted(denominations, reverse=True):
        count, remaining = divmod(remaining, coin)
        change.extend([coin] * count)
    if remaining:
        raise ValueError("denominations cannot make the requested amount")
    return change


def shortest_path(graph, start, target):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == target:
            return path
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None


def topological_sort(graph):
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    indegree = {node: 0 for node in nodes}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1
    ready = deque(sorted(node for node, degree in indegree.items() if degree == 0))
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                ready.append(neighbor)
    if len(order) != len(nodes):
        raise ValueError("graph contains a cycle")
    return order


def caesar_cipher(text, shift, decrypt=False):
    shift = (-shift if decrypt else shift) % 26
    result = []
    for character in text:
        if character.isascii() and character.isalpha():
            base = ord("A") if character.isupper() else ord("a")
            result.append(chr((ord(character) - base + shift) % 26 + base))
        else:
            result.append(character)
    return "".join(result)


def median(values):
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    middle = len(ordered) // 2
    return ordered[middle] if len(ordered) % 2 else (ordered[middle - 1] + ordered[middle]) / 2


def modes(values):
    if not values:
        raise ValueError("values must not be empty")
    counts = {value: values.count(value) for value in set(values)}
    highest = max(counts.values())
    return sorted(value for value, count in counts.items() if count == highest)


def population_standard_deviation(values):
    if not values:
        raise ValueError("values must not be empty")
    mean = sum(values) / len(values)
    return math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))


def text_histogram(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return {key: "*" * counts[key] for key in sorted(counts)}


def shopping_cart_total(items, discount_percent=0, tax_percent=0):
    if not 0 <= discount_percent <= 100 or tax_percent < 0:
        raise ValueError("discount must be 0-100 percent and tax must be non-negative")
    subtotal = sum(price * quantity for price, quantity in items)
    discounted = subtotal * (1 - discount_percent / 100)
    return round(discounted * (1 + tax_percent / 100), 2)


def update_inventory(inventory, product, change):
    updated = dict(inventory)
    new_quantity = updated.get(product, 0) + change
    if new_quantity < 0:
        raise ValueError("inventory quantity cannot be negative")
    updated[product] = new_quantity
    return updated


def expenses_by_category(expenses):
    totals = defaultdict(float)
    for category, amount in expenses:
        totals[category] += amount
    return dict(totals)


def running_account_balance(starting_balance, transactions):
    balance, history = starting_balance, []
    for transaction in transactions:
        balance += transaction
        history.append(balance)
    return history


def records_to_csv(records, fieldnames):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue()


EXAMPLES = [
    ("181 Basic calculator", calculator, (12, "*", 4)),
    ("182 Convert score to letter grade", letter_grade, (87,)),
    ("183 BMI and category", bmi_details, (68, 1.72)),
    ("184 Split bill including tip", split_bill, (86.40, 15, 3)),
    ("185 Luhn check digit validation", is_valid_luhn, ("4532015112830366",)),
    ("186 ISBN-10 validation", is_valid_isbn10, ("0-306-40615-2",)),
    ("187 Tic-tac-toe winner", tic_tac_toe_winner, (["XXX", "OO.", "..."] ,)),
    ("188 Make change with coin denominations", make_change, (87,)),
    ("189 Shortest path in an unweighted graph", shortest_path, ({"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}, "A", "D")),
    ("190 Topological sort", topological_sort, ({"cook": ["eat"], "shop": ["cook"], "eat": []},)),
    ("191 Caesar cipher", caesar_cipher, ("Python is fun!", 3)),
    ("192 Median", median, ([9, 2, 7, 4],)),
    ("193 Mode values", modes, ([1, 2, 2, 3, 3, 3, 4],)),
    ("194 Population standard deviation", population_standard_deviation, ([2, 4, 4, 4, 5, 5, 7, 9],)),
    ("195 Text histogram", text_histogram, (["apple", "pear", "apple", "plum", "apple"],)),
    ("196 Shopping cart with discount and tax", shopping_cart_total, ([(12.50, 2), (4.00, 3)], 10, 8)),
    ("197 Update inventory safely", update_inventory, ({"notebook": 10, "pen": 20}, "pen", -3)),
    ("198 Group expenses by category", expenses_by_category, ([("food", 12.5), ("travel", 20), ("food", 7.5)],)),
    ("199 Running account balance", running_account_balance, (100, [-20, 45, -10])),
    ("200 Write records to CSV text", records_to_csv, ([{"name": "Ari", "score": 95}, {"name": "Bea", "score": 88}], ["name", "score"])),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
