# ==================== VARIABLES ====================

# Variables are named references to objects stored in memory.

name = "Vishal"  # Variable name is known as an identifier.

# Python is dynamically typed, meaning we don't need to
# explicitly declare the data type of a variable.

x = 10
x = "Hello"  # Valid in Python

# Variables are case-sensitive and cannot start with a number.

a, b, c = 10, 20, 30  # Multiple assignment
x = y = z = 10       # Same value assignment

# Swapping variables
a, b = b, a


# ==================== DATA TYPES ====================

a = 10          # Integer
b = "Hello"     # String
c = 10.5        # Float
d = True        # Boolean
e = None        # NoneType (absence of value)
f = 2 + 3j      # Complex

# Collection data types
a = [1, 2, 3]          # List
b = (1, 2, 3)          # Tuple
c = {1, 2, 3}          # Set
d = {"name": "Vishal"} # Dictionary

# type() returns the data type of an object.
print(type(a))

# Mutable: Objects that can be modified after creation.
# Examples: List, Set, Dictionary

# Immutable: Objects that cannot be modified after creation.
# Examples: Integer, Float, String, Tuple, Boolean

# Type Casting: Converting one data type into another.
a = int("10")
b = float(10)
c = str(100)


# ==================== OPERATORS ====================

# Arithmetic Operators: +, -, *, /, //, %, **

print(7 / 2)   # 3.5 (Normal division)
print(7 // 2)  # 3   (Floor division)
print(7 % 2)   # 1   (Remainder)
print(2 ** 3)  # 8   (Exponentiation)

# Floor division rounds towards negative infinity.
print(-7 // 2)  # -4

# Relational/Comparison: ==, !=, >, <, >=, <=
# Returns a boolean value (True or False).

# Assignment: =, +=, -=, *=, /=, //=, %=, **=

x = 10
x += 5  # x = x + 5

# Logical Operators: and, or, not
# and: Both conditions must be true.
# or: At least one condition must be true.
# not: Reverses the truth value.

# Short-circuit evaluation:
# Python evaluates the second operand only when necessary.

# Identity Operators: is, is not
a = [1, 2]
b = [1, 2]

print(a == b)  # True: Compares values
print(a is b)  # False: Compares object identity

# Membership Operators: in, not in
print("h" in "hello")  # True

# Bitwise Operators: &, |, ^, ~, <<, >>
# Perform operations on binary representations of integers.


# ==================== USER INPUT ====================

# input() always returns a string.

a = input("Enter value of a: ")
print(a)

# Taking numerical input using type casting.
age = int(input("Enter age: "))

# Taking multiple integer inputs in a single line.
a, b = map(int, input().split())


# ================ CONDITIONAL STATEMENTS ================

# Used for decision-making based on conditions.
# Python uses indentation to define blocks of code.

marks = 80

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")

# Only the first matching block is executed.

# Falsy values: False, None, 0, "", [], (), {}, set()
# Most other values are considered truthy.

# Ternary Operator (Conditional Expression)
age = 20
result = "Adult" if age >= 18 else "Minor"


# ==================== MATCH-CASE ====================

# Introduced in Python 3.10 for structural pattern matching.
# Alternative to if-elif-else in certain situations.

day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case _:
        print("Invalid day")

# case _ acts as the default case.
# Unlike C++, break statements are not required.


# ==================== LOOPS ====================

# Loops execute a block of code repeatedly.
# Python provides two types: for and while.


# -------------------- FOR LOOP --------------------

# Used to iterate over iterable objects such as
# strings, lists, tuples, dictionaries and range objects.

string = "hello"

for var in string:
    print(var)

for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# enumerate(): Provides both index and value.

for index, value in enumerate(string):
    print(index, value)


# -------------------- WHILE LOOP --------------------

# Executes repeatedly as long as the condition is true.

i = 0
while i < 5:
    print(i)
    i += 1

# for: Preferred when iterating over a sequence.
# while: Preferred when repetition depends on a condition.


# ================ LOOP CONTROL STATEMENTS ================

# break: Terminates the nearest enclosing loop.
# continue: Skips the current iteration.
# pass: Does nothing; used as a placeholder.

# Loop with else:
# Executes when the loop completes normally without break.

for i in range(3):
    print(i)
else:
    print("Loop completed")


# ==================== RANGE ====================

# range() generates an immutable sequence of integers.

# Syntax: range(start, stop, step)
# start: Default is 0
# stop: Compulsory and always excluded
# step: Default is 1 and cannot be zero

range(5)         # 0, 1, 2, 3, 4
range(2, 5)      # 2, 3, 4
range(0, 10, 2)  # 0, 2, 4, 6, 8
range(5, 0, -1)  # 5, 4, 3, 2, 1

# range() returns a range object, not a list.
# It is memory-efficient because it calculates values as
# needed instead of storing every integer individually.

print(list(range(5)))  # [0, 1, 2, 3, 4]

# A range object is an iterable, but not an iterator.