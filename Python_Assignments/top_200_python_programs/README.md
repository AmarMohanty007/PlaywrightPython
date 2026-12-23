# Top 200 Python Programs — with Examples

A collection of 200 standalone, beginner-to-intermediate Python exercises. Every program has its own numbered `.py` file, such as `001_hello_world.py`, and prints a sample input and output when run. The collection uses the Python standard library only.

The category files (`01_fundamentals.py` through `10_practical_programs.py`) retain the grouped implementations as reference modules. The individual files contain the reusable implementation and example needed for each exercise.

## Run the examples

From the project root in PowerShell, run any individual program:

```powershell
python Python_Assignments\top_200_python_programs\001_hello_world.py
python Python_Assignments\top_200_python_programs\200_write_records_to_csv_text.py
```

Run any other numbered `.py` file in the same way. The category modules can also be run to execute all examples in that category:

```python
python Python_Assignments\top_200_python_programs\01_fundamentals.py
```

Python module names cannot begin with a digit, so the numbered files are intended to be run directly or imported using `importlib`.

Invalid arguments are generally reported with `ValueError` or `ZeroDivisionError` rather than silently producing a misleading result. Some examples (email-format checks, password checks, ISBN/Luhn checks) demonstrate simple local rules and are not substitutes for production validation.

## Index

### 001–020 — Fundamentals (`01_fundamentals.py`)

001 Hello World; 002 add two numbers; 003 swap values; 004 even check; 005 odd check; 006 largest of three; 007 leap year; 008 factorial; 009 multiplication table; 010 sum first n integers; 011 sum digits; 012 reverse integer; 013 numeric palindrome; 014 Armstrong number; 015 prime check; 016 primes up to limit; 017 greatest common divisor; 018 least common multiple; 019 Fibonacci sequence; 020 Celsius to Fahrenheit.

### 021–040 — Strings (`02_strings.py`)

021 uppercase; 022 lowercase; 023 character count; 024 count vowels; 025 remove vowels; 026 character frequency; 027 first non-repeating character; 028 remove duplicate characters; 029 reverse word order; 030 count words; 031 title case; 032 anagram check; 033 pangram check; 034 longest word; 035 count substring; 036 replace spaces; 037 longest common prefix; 038 run-length encoding; 039 basic email-format check; 040 camel case to snake case.

### 041–060 — Lists and tuples (`03_lists_tuples.py`)

041 sum list; 042 average; 043 minimum and maximum; 044 remove duplicates while keeping order; 045 second-largest distinct value; 046 reverse list; 047 rotate right; 048 split into chunks; 049 flatten one level; 050 merge sorted lists; 051 common values; 052 symmetric difference; 053 value frequencies; 054 cumulative sums; 055 pairs with target sum; 056 move zeros to end; 057 maximum subarray sum; 058 transpose matrix; 059 add matrices; 060 unpack coordinate tuple.

### 061–080 — Dictionaries and sets (`04_dictionaries_sets.py`)

061 invert dictionary (retaining duplicate values); 062 merge dictionaries; 063 sort by value; 064 filter by minimum value; 065 word frequency; 066 group by first letter; 067 dictionary of squares; 068 safe lookup; 069 flatten nested dictionary; 070 remove selected keys; 071 item with largest value; 072 sort by key; 073 set union; 074 set intersection; 075 set difference; 076 subset check; 077 unique words; 078 shared characters; 079 count unique values; 080 merge frequency maps.

### 081–100 — Searching and algorithms (`05_algorithms.py`)

081 linear search; 082 binary search; 083 bubble sort; 084 selection sort; 085 insertion sort; 086 merge sort; 087 quick sort; 088 check sorted order; 089 find missing number in 0..n; 090 find duplicate values; 091 first duplicate; 092 remove target value; 093 binary-search insertion index; 094 counting sort; 095 merge intervals; 096 balanced brackets; 097 decimal to binary; 098 binary to decimal; 099 decimal to arbitrary base; 100 Roman numeral to integer.

### 101–120 — Math and recursion (`06_math_recursion.py`)

101 recursive factorial; 102 Fibonacci number at index; 103 recursive list sum; 104 integer exponentiation; 105 recursive GCD; 106 count digits; 107 perfect number; 108 abundant number; 109 strong number; 110 amicable numbers; 111 Harshad number; 112 happy number; 113 integer square root; 114 Euclidean distance; 115 quadratic equation roots; 116 circle area; 117 Heron's triangle area; 118 simple interest; 119 compound amount; 120 solve `a*x + b = 0`.

### 121–140 — Object-oriented programming (`07_oop.py`)

121 Circle class; 122 Rectangle class; 123 Student class; 124 BankAccount; 125 Employee; 126 Book string representation; 127 class variable / instance counter; 128 class-method factory; 129 static-method validation; 130 inheritance and override; 131 polymorphism; 132 properties; 133 encapsulation; 134 dataclass; 135 enum; 136 custom exception; 137 iterable countdown; 138 context manager; 139 operator overloading; 140 composition.

### 141–160 — Files, dates, and utilities (`08_files_dates_utilities.py`)

141 temporary-file write/read; 142 count lines; 143 safe temporary-file copy; 144 JSON round trip; 145 read CSV text; 146 inspect a path; 147 handle division by zero; 148 parse integer safely; 149 basic password rules; 150 days between dates; 151 format ISO datetime; 152 weekday; 153 days until target; 154 parse URL; 155 encode query parameters; 156 SHA-256 digest; 157 deterministic UUID; 158 Base64 round trip; 159 text statistics; 160 remove blank lines.

### 161–180 — Generators, functional programming, and collections (`09_generators_functional.py`)

161 squares generator; 162 Fibonacci generator; 163 flatten with a generator; 164 call-recording decorator; 165 memoized Fibonacci; 166 product with `reduce`; 167 uppercase with `map`; 168 filter positive values; 169 group words by length; 170 Cartesian product; 171 unique permutations; 172 combinations; 173 most-common words; 174 rotate deque; 175 kth-largest value; 176 insert into sorted list; 177 extract emails; 178 extract integers; 179 normalize whitespace; 180 URL-style slug.

### 181–200 — Practical mini-programs (`10_practical_programs.py`)

181 calculator; 182 letter grade; 183 BMI and category; 184 split bill; 185 Luhn check; 186 ISBN-10 check; 187 tic-tac-toe winner; 188 make change; 189 shortest path in an unweighted graph; 190 topological sort; 191 Caesar cipher; 192 median; 193 modes; 194 population standard deviation; 195 text histogram; 196 shopping-cart total; 197 safe inventory update; 198 group expenses; 199 running account balance; 200 write records to CSV text.
