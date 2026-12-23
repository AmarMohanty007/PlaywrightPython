"""Programs 001-020: beginner-friendly Python fundamentals with runnable examples."""


def hello_world():
    """Return the classic greeting."""
    return "Hello, World!"


def add_numbers(a, b):
    return a + b


def swap_values(a, b):
    return b, a


def is_even(number):
    return number % 2 == 0


def is_odd(number):
    return number % 2 != 0


def largest_of_three(a, b, c):
    return max(a, b, c)


def is_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def factorial(number):
    if number < 0:
        raise ValueError("factorial is undefined for negative integers")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def multiplication_table(number, through=10):
    return [f"{number} x {value} = {number * value}" for value in range(1, through + 1)]


def sum_first_n(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    return number * (number + 1) // 2


def sum_digits(number):
    return sum(int(digit) for digit in str(abs(number)))


def reverse_integer(number):
    sign = -1 if number < 0 else 1
    return sign * int(str(abs(number))[::-1])


def is_numeric_palindrome(number):
    text = str(number)
    return text == text[::-1]


def is_armstrong_number(number):
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == number


def is_prime(number):
    if number < 2:
        return False
    return all(number % divisor for divisor in range(2, int(number ** 0.5) + 1))


def primes_up_to(limit):
    return [number for number in range(2, limit + 1) if is_prime(number)]


def greatest_common_divisor(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def least_common_multiple(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // greatest_common_divisor(a, b)


def fibonacci_sequence(count):
    if count < 0:
        raise ValueError("count must be non-negative")
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


EXAMPLES = [
    ("001 Hello World", hello_world, ()),
    ("002 Add two numbers", add_numbers, (8, 5)),
    ("003 Swap values", swap_values, ("left", "right")),
    ("004 Check even", is_even, (12,)),
    ("005 Check odd", is_odd, (7,)),
    ("006 Largest of three", largest_of_three, (12, 30, 21)),
    ("007 Leap year", is_leap_year, (2024,)),
    ("008 Factorial", factorial, (5,)),
    ("009 Multiplication table", multiplication_table, (4, 5)),
    ("010 Sum first n integers", sum_first_n, (10,)),
    ("011 Sum digits", sum_digits, (4821,)),
    ("012 Reverse integer", reverse_integer, (-1234,)),
    ("013 Numeric palindrome", is_numeric_palindrome, (1221,)),
    ("014 Armstrong number", is_armstrong_number, (153,)),
    ("015 Prime check", is_prime, (29,)),
    ("016 Primes up to limit", primes_up_to, (20,)),
    ("017 Greatest common divisor", greatest_common_divisor, (48, 18)),
    ("018 Least common multiple", least_common_multiple, (12, 18)),
    ("019 Fibonacci sequence", fibonacci_sequence, (8,)),
    ("020 Celsius to Fahrenheit", celsius_to_fahrenheit, (25,)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
