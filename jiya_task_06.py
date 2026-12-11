# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Jiya Maheshwar
#  GitHub username : jiyamaheshwari2007-bot
#  Date            : 11/12/2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 06 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_06.py   (no spaces)
#                    e.g. ali_raza_task_06.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download marks.csv from the CodeStart GitHub repo and save
#  it in the SAME folder as this file (needed for Task 4).
#  Install the libraries once, in the VS Code terminal:
#      pip install pandas openpyxl     (Mac: pip3 install ...)
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction: 8
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction: Hi (printed inside g), then None (g has no return)
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction: 15
#
# 4)  print(round(7.456, 1))
#     My prediction: 7.5
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction: 7.0
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction: 0 a  (first line), 1 b  (second line)

print("--- Exercise 1 ---")

# 1)
def f(x):
    return x * 2
print(f(4))

# 2)
def g():
    print("Hi")
r = g()
print(r)

# 3)
def h(a, b=10):
    return a + b
print(h(5))

# 4)
print(round(7.456, 1))

# 5)
import math
print(math.sqrt(49))

# 6)
for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print the average of 72 and 95, then
# print the square root of 16. It has 4 bugs.
#
#     def average(nums)
#         total = sum(nums)
#         avg = total / len(nums)
#
#     result = average(72, 95)
#     print(f"Average: {result}")
#
#     import maths
#     print(maths.sqrt(16))
#
# Hint: one bug gives no error at all. The average prints as
# None. Why?
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

print("--- Exercise 2 ---")

def average(nums):                  # Bug 1: the def line was missing a colon ":"
    total = sum(nums)
    avg = total / len(nums)
    return avg                      # Bug 2: no return, so the function gave back None

result = average([72, 95])          # Bug 3: average() takes ONE list, not two separate numbers
print(f"Average: {result}")

import math                         # Bug 4: the module is called "math", not "maths"
print(math.sqrt(16))


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
# Write two functions:
#   calc_bmi(weight, height)  -> returns weight / height ** 2
#   bmi_category(bmi)         -> returns "Underweight" (below
#                                18.5), "Normal" (below 25),
#                                "Overweight" (below 30) or
#                                "Obese"
# Then ask for weight (kg) and height (m), call both
# functions, and print the result rounded to 2 decimals.
#
# Example:
#   Weight (kg): 68
#   Height (m): 1.72
#   BMI: 22.99 (Normal)
#
# Bonus: move both functions into health.py and import them.
#
# Write your code below:

print("--- Exercise 3 ---")

def calc_bmi(weight, height):
    """Return the BMI for a weight in kg and a height in metres."""
    return weight / height ** 2


def bmi_category(bmi):
    """Return the BMI category name for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))
bmi = calc_bmi(weight, height)
category = bmi_category(bmi)
print(f"BMI: {round(bmi, 2)} ({category})")

# Bonus: to use health.py, create a new file called health.py in
# the SAME folder, and paste the two functions into it:
#
#     # health.py
#     def calc_bmi(weight, height):
#         """Return the BMI for a weight in kg and a height in metres."""
#         return weight / height ** 2
#
#     def bmi_category(bmi):
#         """Return the BMI category name for a BMI value."""
#         if bmi < 18.5:
#             return "Underweight"
#         elif bmi < 25:
#             return "Normal"
#         elif bmi < 30:
#             return "Overweight"
#         else:
#             return "Obese"
#
# Then delete the two functions from this file and import them:
#
#     from health import calc_bmi, bmi_category


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
# Write these three functions. Each one must RETURN its answer
# (not print it) and have a one-line docstring.
#   circle_area(r) -> the area of a circle (use math.pi)
#   is_even(n)     -> True if n is even, otherwise False
#   c_to_f(c)      -> Celsius to Fahrenheit (c * 9 / 5 + 32)
# Then call each one with test values and print the results.
#
# Example:
#   circle_area(3) -> 28.27   (rounded to 2 decimals)
#   is_even(7)     -> False
#   c_to_f(37)     -> 98.6
#
# Write your code below:

print("--- Task 1 ---")

import math


def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * r ** 2


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def c_to_f(c):
    """Convert a temperature from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


print(round(circle_area(3), 2))     # 28.27
print(round(circle_area(5), 2))     # 78.54
print(is_even(7))                   # False
print(is_even(10))                  # True
print(c_to_f(37))                   # 98.6
print(c_to_f(0))                    # 32.0


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction: Salam, Sara!
#     (Correct. The second argument replaces the default "Hello".)
#
# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction: 5 (printed inside add), then None
#     (Correct. add() prints but has no return, so x is None.)
#
# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction: (1, 9)
#     (Correct. Returning two values gives back a tuple.)
#
# 4)  print(divmod(17, 5))
#     My prediction: (3, 2)
#     (Correct. 17 divided by 5 is 3, remainder 2.)
#
# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction: ['fig', 'kiwi', 'mango']
#     (Correct. Sorted by length: 3, 4, 5 letters.)
#
# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction: 5
#     (Correct. ceil always rounds UP to the next whole number.)

print("--- Task 2 ---")

# 1)
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Sara", "Salam"))

# 2)
def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)

# 3)
def min_max(nums):
    return min(nums), max(nums)
print(min_max([4, 9, 1]))

# 4)
print(divmod(17, 5))

# 5)
print(sorted(["kiwi", "fig", "mango"], key=len))

# 6)
from math import ceil
print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should define a function that returns the
# total of a list, call it, and save the total to total.txt.
# It has 4 bugs.
#
#     def get_total(nums):
#         total = 0
#         for n in nums:
#             total += n
#     return total
#
#     result = get_total([10, 20, 30])
#     print(total)
#
#     with open("total.txt", "r") as f:
#         f.write(result)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
# Hint: write() only accepts strings.

print("--- Task 3 ---")

def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                    # Bug 1: "return" was not indented, so it sat outside the function

result = get_total([10, 20, 30])
print(result)                       # Bug 2: "total" only exists inside the function; print "result" instead

with open("total.txt", "w") as f:   # Bug 3: "r" is read mode; we need "w" (write) to save to the file
    f.write(str(result))            # Bug 4: write() only accepts strings, so convert the number with str()


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
# marks.csv looks like this:
#     name,marks
#     Ali,72
#     Sara,95
#     Omar,64
#     Hina,88
#
# 1. Write a function get_grade(marks) that returns:
#      A (90+), B (80+), C (70+), D (50+), otherwise F
# 2. Read marks.csv with csv.DictReader.
#    Remember: the marks come in as strings, so use int().
# 3. For each student, build a line like  "Ali: 72 - C"
# 4. Print every line and save them all to report.txt
# 5. Print the class average at the end.
#
# Expected output:
#   Ali: 72 - C
#   Sara: 95 - A
#   Omar: 64 - D
#   Hina: 88 - B
#   Class average: 79.75
#
# Bonus: read the same file with pandas (pd.read_csv) and
# print df["marks"].mean() to check your average.
#
# Write your code below:

print("--- Task 4 ---")

import csv


def get_grade(marks):
    """Return the letter grade for a marks value."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


lines = []
all_marks = []

with open("marks.csv", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        marks = int(row["marks"])               # marks come in as strings, so convert
        lines.append(f"{name}: {marks} - {get_grade(marks)}")
        all_marks.append(marks)

# Print every line
for line in lines:
    print(line)

# Save all lines to report.txt
with open("report.txt", "w") as out:
    out.write("\n".join(lines) + "\n")

# Class average
class_average = sum(all_marks) / len(all_marks)
print(f"Class average: {class_average}")

# Bonus: check the average with pandas
import pandas as pd

df = pd.read_csv("marks.csv")
print(df["marks"].mean())


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Turn a calculation from YOUR field into a function. It must
# take parameters, return a value and have a docstring.
# Choose ONE option (or create your own):
#
#   Option A: GC content
#     gc_content(seq) returns the percentage of G and C in a
#     DNA sequence.
#     Example: gc_content("ATGCGC") -> 66.67
#
#   Option B: Dilution calculator (C1V1 = C2V2)
#     dilution_volume(c1, c2, v2) returns V1, the volume of
#     stock you need.
#     Example: dilution_volume(10, 2, 50) -> 10.0
#
#   Option C: Your own idea
#     Any formula from your subject. Describe it in a comment
#     first, then call your function with at least 2 test
#     values.
#
# Write your code below:

print("--- Task 5 ---")

# I chose Option A: GC content


def gc_content(seq):
    """Return the percentage of G and C bases in a DNA sequence."""
    seq = seq.upper()
    if len(seq) == 0:
        return 0.0
    gc_count = seq.count("G") + seq.count("C")
    return round(gc_count / len(seq) * 100, 2)


print(gc_content("ATGCGC"))        # 66.67
print(gc_content("AAAA"))          # 0.0
print(gc_content("GGCC"))          # 100.0
print(gc_content("atgcatgc"))      # 50.0
