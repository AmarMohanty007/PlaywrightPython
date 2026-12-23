"""Programs 101-120: mathematical problems, recursion, and numeric checks."""

import cmath
import math


def recursive_factorial(number):
    if number < 0:
        raise ValueError("factorial is undefined for negative integers")
    return 1 if number < 2 else number * recursive_factorial(number - 1)


def fibonacci_nth(index):
    if index < 0:
        raise ValueError("index must be non-negative")
    if index < 2:
        return index
    return fibonacci_nth(index - 1) + fibonacci_nth(index - 2)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def integer_power(base, exponent):
    if exponent < 0:
        return 1 / integer_power(base, -exponent)
    if exponent == 0:
        return 1
    half = integer_power(base, exponent // 2)
    squared = half * half
    return squared if exponent % 2 == 0 else base * squared


def recursive_gcd(a, b):
    return abs(a) if b == 0 else recursive_gcd(b, a % b)


def count_digits(number):
    return len(str(abs(number)))


def proper_divisor_sum(number):
    if number < 1:
        return 0
    total = 1 if number > 1 else 0
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor
            partner = number // divisor
            if partner != divisor:
                total += partner
    return total


def is_perfect_number(number):
    return number > 0 and proper_divisor_sum(number) == number


def is_abundant_number(number):
    return number > 0 and proper_divisor_sum(number) > number


def is_strong_number(number):
    if number < 0:
        return False
    return sum(math.factorial(int(digit)) for digit in str(number)) == number


def are_amicable(first, second):
    return first != second and proper_divisor_sum(first) == second and proper_divisor_sum(second) == first


def is_harshad_number(number):
    digit_sum = sum(int(digit) for digit in str(abs(number)))
    return number > 0 and digit_sum > 0 and number % digit_sum == 0


def is_happy_number(number):
    seen = set()
    while number != 1 and number not in seen:
        seen.add(number)
        number = sum(int(digit) ** 2 for digit in str(abs(number)))
    return number == 1


def integer_square_root(number):
    if number < 0:
        raise ValueError("square root is undefined for negative integers")
    return math.isqrt(number)


def euclidean_distance(point_a, point_b):
    return math.dist(point_a, point_b)


def quadratic_roots(a, b, c):
    if a == 0:
        raise ValueError("a must be non-zero for a quadratic equation")
    discriminant = b * b - 4 * a * c
    return ((-b + cmath.sqrt(discriminant)) / (2 * a), (-b - cmath.sqrt(discriminant)) / (2 * a))


def circle_area(radius):
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return math.pi * radius ** 2


def triangle_area_heron(side_a, side_b, side_c):
    sides = (side_a, side_b, side_c)
    if min(sides) <= 0 or any(a + b <= c for a, b, c in ((side_a, side_b, side_c), (side_a, side_c, side_b), (side_b, side_c, side_a))):
        raise ValueError("side lengths must form a valid triangle")
    semiperimeter = sum(sides) / 2
    return math.sqrt(semiperimeter * math.prod(semiperimeter - side for side in sides))


def simple_interest(principal, annual_rate_percent, years):
    return principal * annual_rate_percent * years / 100


def compound_amount(principal, annual_rate_percent, years, compounds_per_year=1):
    if compounds_per_year <= 0:
        raise ValueError("compounds_per_year must be positive")
    return principal * (1 + annual_rate_percent / (100 * compounds_per_year)) ** (compounds_per_year * years)


def solve_linear_equation(a, b):
    """Solve a*x + b = 0; return None when every x is a solution."""
    if a == 0:
        if b == 0:
            return None
        raise ValueError("equation has no solution")
    return -b / a


EXAMPLES = [
    ("101 Recursive factorial", recursive_factorial, (6,)),
    ("102 Fibonacci number at index", fibonacci_nth, (10,)),
    ("103 Recursive list sum", recursive_sum, ([1, 2, 3, 4, 5],)),
    ("104 Integer exponentiation", integer_power, (2, -3)),
    ("105 Recursive greatest common divisor", recursive_gcd, (84, 30)),
    ("106 Count digits", count_digits, (-123456,)),
    ("107 Perfect number", is_perfect_number, (28,)),
    ("108 Abundant number", is_abundant_number, (12,)),
    ("109 Strong number", is_strong_number, (145,)),
    ("110 Amicable numbers", are_amicable, (220, 284)),
    ("111 Harshad number", is_harshad_number, (18,)),
    ("112 Happy number", is_happy_number, (19,)),
    ("113 Integer square root", integer_square_root, (80,)),
    ("114 Euclidean distance", euclidean_distance, ((0, 0), (3, 4))),
    ("115 Quadratic equation roots", quadratic_roots, (1, 0, 1)),
    ("116 Circle area", circle_area, (3,)),
    ("117 Triangle area by Heron's formula", triangle_area_heron, (3, 4, 5)),
    ("118 Simple interest", simple_interest, (1000, 5, 2)),
    ("119 Compound amount", compound_amount, (1000, 5, 2, 4)),
    ("120 Solve linear equation ax + b = 0", solve_linear_equation, (4, -12)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
