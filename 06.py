                                                  Functions
      
      
#   A function is a block of code that performs a specific task and can be reused whenever needed.

# 1. Why Functions Are Needed

# Imagine you want to greet multiple people.

# Without functions:

# print("Hello Harsh")
# print("Hello Rahul")
# print("Hello Aman")
# print("Hello Neha")

# This becomes repetitive.

# With a function:

# def greet(name):
#     print("Hello", name)

# greet("Harsh")
# greet("Rahul")
# greet("Aman")
# greet("Neha")

# Cleaner and reusable.

# 2. Defining a Function
# Syntax
# def function_name(parameters):
#     code

# Example:

# def greet():
#     print("Hello World")

# This creates the function but does not run it.

# 3. Calling a Function

# To run a function, you must call it.

# def greet():
#     print("Hello World")

# greet()

# Output:

# Hello World


# 4. Function with Parameters

# Parameters allow functions to accept input.

# Example:

# def greet(name):
#     print("Hello", name)

# Call it:

# greet("Harsh")

# Output:

# Hello Harsh


# 5. Multiple Parameters

# Example:

# def add(a, b):
#     print(a + b)

# add(5,3)

# Output:
# 8


# 6. Return Statement

# Functions often return a result instead of printing it.

# Example:

# def add(a,b):
#     return a + b

# result = add(5,4)

# print(result)

# Output:

# 9

# Difference:

# print → displays value
# return → sends value back to caller





# 7. Function vs Return Example
# Using print
# def add(a,b):
#     print(a+b)

# add(3,4)

# Output:

# 7

# But you cannot reuse it easily.

# Using return
# def add(a,b):
#     return a+b

# x = add(3,4)

# print(x*2)

# Output:

# 14

# Return makes functions more useful.




# 8. Default Parameters

# You can give parameters default values.

# Example:

# def greet(name="Guest"):
#     print("Hello", name)

# greet()
# greet("Harsh")

# Output:

# Hello Guest
# Hello Harsh
# 9. Keyword Arguments

# You can pass arguments by name.

# Example:

# def introduce(name, age):
#     print(name, age)

# introduce(age=21, name="Harsh")

# Output:

# Harsh 21

# Order does not matter when using keywords.

# 10. Arbitrary Arguments (*args)

# Allows a function to accept multiple arguments.

# Example:

# def add_numbers(*numbers):
#     print(sum(numbers))

# add_numbers(1,2,3,4)

# Output:

# 10



# Python collects arguments into a tuple.

# 11. Arbitrary Keyword Arguments (**kwargs)

# Used for multiple key-value inputs.

# Example:

# def show_info(**data):
#     print(data)

# show_info(name="Harsh", age=21)

# Output:

# {'name': 'Harsh', 'age': 21}



# 12. Lambda Functions (Anonymous Functions)

# A lambda function is a small one-line function.

# Syntax:

# lambda arguments : expression

# Example:

# add = lambda a,b : a+b

# print(add(5,3))

# Output:

# 8


# 13. Function Scope

# Scope means where a variable is accessible.

# Two types:

# Local scope

# Global scope

# Local Variable

# Defined inside a function.

# Example:

# def test():
#     x = 10
#     print(x)

# test()

# x exists only inside the function.

# Global Variable

# Defined outside a function.

# Example:

# x = 20

# def test():
#     print(x)

# test()

# Output:

# 20


# 14. Global Keyword

# Used when modifying global variables.

# Example:

# x = 5

# def change():
#     global x
#     x = 10

# change()
# print(x)

# Output:

# 10



# 15. Recursive Functions

# A function that calls itself.

# Example: factorial

# 5! = 5 × 4 × 3 × 2 × 1

# Python code:

# def factorial(n):

#     if n == 1:
#         return 1

#     return n * factorial(n-1)

# print(factorial(5))

# Output:

# 120


# 16. Docstrings

# Used to document functions.

# Example:

# def add(a,b):
#     """This function adds two numbers"""
#     return a+b

# Docstring helps explain what the function does.

# 17. Example Real Program

# Check even or odd.

# def is_even(num):

#     if num % 2 == 0:
#         return True

#     return False

# print(is_even(10))

# Output:

# True

# 18. Another Example

# Area of rectangle.

# def area(length, width):
#     return length * width

# print(area(5,4))

# Output:

# 20
# Quick Summary
# Concept	Meaning
# Function	reusable block of code
# Parameter	input to function
# Return	send result back
# Default parameter	fallback value
# *args	multiple inputs
# **kwargs	multiple named inputs
# Lambda	small anonymous function
# Simple Mental Model

# Think of functions like machines.

# Input → Function → Output

# Example:

# 5 , 4 → add() → 9