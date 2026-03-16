                                  Conditionals
 
#  Conditionals in Python allow a program to make decisions.

# In simple words:

# Conditionals let a program choose what code to run depending on a condition.

# Example in real life:

# If it is raining → take umbrella
# Else → go normally

# Programs work the same way.

# 1. What is a Conditional?

# A conditional statement checks a condition.

# If the condition is True, some code runs.
# If it is False, something else may run.

# Basic idea:

# IF condition is true
#     run this code
# ELSE
#     run another code



# 2. if Statement

# The if statement checks a condition.

# Syntax
# if condition:
#     code_to_run

# Important:

# Python uses :` after the condition

# Code must be indented

# Example
# age = 20

# if age >= 18:
#     print("You can vote")

# Output

# You can vote

# Explanation:

# age >= 18 → True

# So the code runs.

# Example when condition is False
# age = 15

# if age >= 18:
#     print("You can vote")

# Output

# (no output)

# Because condition is False.



# 3. if-else Statement

# Used when there are two possible outcomes.

# Syntax
# if condition:
#     code_if_true
# else:
#     code_if_false
# Example
# age = 16

# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")

# Output

# Minor

# Explanation

# age >= 18 → False

# So the else block runs.

# 4. if-elif-else Statement

# Used when there are multiple conditions.

# Syntax
# if condition1:
#     code
# elif condition2:
#     code
# elif condition3:
#     code
# else:
#     code



# Python checks conditions from top to bottom.

# Example: Marks grading
# marks = 75

# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")

# Output

# Grade B

# Explanation

# marks = 75

# First condition:

# 75 >= 90 → False

# Second condition:

# 75 >= 75 → True

# So Python stops there.

# 5. Multiple Conditions with Logical Operators

# You can combine conditions using:

# and
# or
# not
# Example using and
# age = 25
# salary = 40000



# if age > 18 and salary > 30000:
#     print("Eligible for loan")

# Both conditions must be True.

# Example using or
# day = "Sunday"

# if day == "Saturday" or day == "Sunday":
#     print("Weekend")

# At least one condition must be True.

# Example using not
# logged_in = False

# if not logged_in:
#     print("Please login")

# Output

# Please login
# 6. Nested Conditionals

# A conditional inside another conditional.

# Example
# age = 20
# has_license = True

# if age >= 18:
#     if has_license:
#         print("You can drive")

# Explanation:

# First check:

# age >= 18

# Then check:

# has_license

# Both must be true.




# 7. Shorthand Conditional (Ternary Operator)

# Python has a short form of if-else.

# Syntax:

# value_if_true if condition else value_if_false
# Example
# age = 20

# status = "Adult" if age >= 18 else "Minor"

# print(status)

# Output

# Adult


# 8. Checking Multiple Values

# Example:

# num = 10

# if num > 0:
#     print("Positive")
# elif num == 0:
#     print("Zero")
# else:
#     print("Negative")


# 9. Truthy and Falsy Values

# Python allows conditions like:

# if value:

# Some values are False automatically.

# Falsy values:

# False
# 0
# None
# ''
# []
# {}

# Everything else is True.

# Example
# name = ""

# if name:
#     print("Name exists")
# else:
#     print("Name is empty")

# Output

# Name is empty


# 10. pass Statement

# Used when a block must exist but you don't want to write code yet.

# Example:

# age = 20

# if age > 18:
#     pass

# pass does nothing but avoids errors.

# 11. Using in with Conditionals

# Example:

# fruits = ["apple","banana","mango"]

# if "apple" in fruits:
#     print("Apple exists")

# Output

# Apple exists



# 12. Common Beginner Mistakes


# Mistake 1

# Forgetting colon

# ❌ Wrong

# if age > 18

# ✔ Correct

# if age > 18:
# Mistake 2

# Indentation error

# Python requires indentation.

# ❌ Wrong

# if age > 18:
# print("Adult")

# ✔ Correct

# if age > 18:
#     print("Adult")


# 13. Real Example Program

# Even or Odd
# num = 7

# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# Output

# Odd

# Explanation

# 7 % 2 = 1
# 14. Real World Example
# Login check
# username = "admin"
# password = "1234"

# if username == "admin" and password == "1234":
#     print("Login successful")
# else:
#     print("Invalid credentials")
# Quick Summary
# Keyword	Purpose
# if	check condition
# else	run if condition false
# elif	check another condition
# and	both conditions true
# or	one condition true
# not	reverse condition
# Simple Mental Model

# Think like this:

# IF something is true
#     do this

# ELSE
#     do something else

# Programs make decisions using conditionals.