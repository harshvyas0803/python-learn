           Comparision
            
#            m = = n (only values are compared)

#            m is n  (value & address both are compared)


-------------------------------------------------------------------------------------------------------------------
                         # Display
                          
#Python objects have two string representations:

# User-friendly representation

# Developer/debug representation

# These are handled by str() and repr().


# 1. print() — Display Output to the User

# print() is a built-in function used to show output on the screen.

# Basic Example-
# print("Hello World")

# Output

# Hello World

# Printing Variables
# name = "Harsh"
# age = 21

# print(name)
# print(age)

# Output

# Harsh
# 21
# Printing Multiple Values
# name = "Harsh"
# age = 21

# print("Name:", name, "Age:", age)

# Output

# Name: Harsh Age: 21

# print() Automatically Uses str()

# When you do:

# name = "Harsh"
# print(name)

# Python internally does:

# print(str(name))

# So print() converts objects to a readable string format.

# Useful print() Parameters

# 1)Separator (sep)
# print("Python", "Java", "Go", sep="-")

# Output

# Python-Java-Go

# Default separator is a space.


#2) End parameter

# Controls what appears after printing.

# print("Hello", end=" ")
# print("World")

# Output

# Hello World

# Default end is \n (new line).

# Printing Different Data Types
# x = 10
# y = 3.14
# name = "Harsh"

# print(x)
# print(y)
# print(name)


# 2. str() — User Friendly Representation

# str() converts an object into a readable string.

# It is meant for humans.

# Example
# x = 10
# print(str(x))

# Output

# 10
# Example with List
# numbers = [1,2,3]
# print(str(numbers))

# Output

# [1, 2, 3]

# Readable and simple.

# Example with Custom Object
# class Person:
#     def __str__(self):
#         return "Person object"

# p = Person()

# print(str(p))

# Output

# Person object


# 3. repr() — Developer Representation

# repr() returns the official representation of an object.

# Goal:

# The output should ideally be something that could recreate the object.

# It is mainly used for debugging and developers.

# Example
# x = "hello"
# print(repr(x))

# Output

# 'hello'

# Notice:

# Quotes appear

# Because it shows exact Python representation

# Compare str() vs repr()

# Example:

# text = "Hello"
# print(str(text))
# print(repr(text))

# Output

# Hello
# 'Hello'

# Explanation:

# Function	Output	Purpose
# str()	Hello	readable
# repr()	'Hello'	exact Python representation
# Example With Newline Character
# text = "Hello\nWorld"
# Using print()
# print(text)

# Output

# Hello
# World
# Using repr()
# print(repr(text))

# Output

# 'Hello\nWorld'

# Now you see the actual characters.

# This helps debugging.


# 4. Relationship Between Them

# Python internally works like this:

# print() → calls str()
# repr() → calls __repr__()
# str() → calls __str__()
# Example Showing the Difference
# class Person:

#     def __str__(self):
#         return "Person for users"

#     def __repr__(self):
#         return "Person('developer view')"

# p = Person()

# print(p)
# print(str(p))
# print(repr(p))

# Output

# Person for users
# Person for users
# Person('developer view')
# Real Example (Why repr() Exists)

# Imagine debugging a list.

# items = ["apple", "banana"]
# print(items)

# Output

# ['apple', 'banana']

# This is actually repr-style output, because Python wants to show the exact object structure.

# Important Rule

# Python tries to follow this priority:

# __repr__() first

# __str__() if available

# When Each is Used
# print()

# Used when you want to display output.

# Example

# print("Result:", 10)
# str()

# Used when converting something to human readable text.

# Example

# text = str(10)
# repr()

# Used when debugging or inspecting objects.

# Example

# repr("hello")
# Quick Comparison
# Function            	Purpose	Example
# print()	          display output	print("hello")
# str()	                readable format	str(10)
# repr()	         developer format	repr("hello")
# Visual Example
# text = "Hello\nWorld"

# print(text)
# print(str(text))
# print(repr(text))

# Output

# Hello
# World

# Hello
# World

# 'Hello\nWorld'
# One Very Important Thing Most Beginners Don't Know

# If you just type a variable in the Python interpreter:

# x = "hello"
# x

# Python automatically calls:

# repr(x)

# That is why you see:

# 'hello'
# Simple Memory Trick
# print() → show to user
# str()   → readable text
# repr()  → developer/debug text

--------------------------------------------------------------------------------------------------------------------
# Operators-

# Operators in Python are symbols used to perform operations on values or variables.

# Example:

# 5 + 3

# Here:

# 5 and 3 → operands

# + → operator

# So the operator tells Python what action to perform.

# Think of it like:

# operand  operator  operand
#    5        +        3
# Types of Operators in Python

# Python mainly has 7 types of operators:

# Arithmetic Operators

# Comparison Operators

# Assignment Operators

# Logical Operators

# Bitwise Operators

# Membership Operators

# Identity Operators

# Let's understand each in simple words with examples.

# 1. Arithmetic Operators (Math Operations)

# These operators perform mathematical calculations.

# Operator	            Meaning	Example
# +	Addition	             5 + 3
# -	Subtraction	             5 - 3
# *	Multiplication	         5 * 3
# /	Division	             10 / 2
# // Floor division	         10 // 3
# %	Modulus	                 10 % 3
# **	Power	             2 ** 3


# Addition (+)
# a = 5
# b = 3

# print(a + b)

# Output
# 8



# Subtraction (-)
# print(10 - 4)

# Output
# 6


# Multiplication (*)
# print(4 * 5)


# Output
# 20

# Division (/)
# print(10 / 2)

# Output

# 5.0

# Notice division always returns float.

# Floor Division (//)

# Returns the integer part only.

# print(10 // 3)

# Output

# 3

# Because:

# 10 / 3 = 3.333

# Floor division removes decimal.

# Modulus (%)

# Returns remainder.

# print(10 % 3)

# Output

# 1

# Because:

# 10 = 3 × 3 + 1
# Exponent (**)

# Power operator.

# print(2 ** 3)

# Output

# 8

# Because:

# 2 × 2 × 2 = 8



# 2. Comparison Operators

# These operators compare values.

# They always return True or False.

# Operator	Meaning
# ==	Equal
# !=	Not equal
# >	Greater than
# <	Less than
# >=	Greater than equal
# <=	Less than equal
# Example
# print(5 > 3)

# Output

# True
# print(5 == 5)

# Output

# True
# print(5 != 3)

# Output

# True

# Example in real program:

# age = 20

# if age >= 18:
#     print("You can vote")
# 3. Assignment Operators

# Assignment operators store values in variables.

# Basic assignment:

# x = 10

# Here = assigns value.

# Combined Assignment Operators
# Operator	  Example	      Same as
# +=	      x += 5	      x = x + 5
# -=	      x -= 5	      x = x - 5
# *=	      x *= 5	      x = x * 5
# /=	      x /= 5	      x = x / 5

# Example:

# x = 10
# x += 5

# print(x)

# Output

# 15

# Another example:

# x = 20
# x -= 4

# print(x)

# Output

# 16
# 4. Logical Operators

# Used when working with conditions.

# Operator	Meaning
# and	both conditions true
# or	at least one true
# not	reverses condition
# AND
# print(True and True)

# Output

# True

# Example:

# age = 25
# salary = 50000

# print(age > 18 and salary > 30000)

# Output

# True

# Both conditions are true.

# OR
# print(True or False)

# Output

# True

# Example:

# print(5 > 10 or 10 > 5)

# Output

# True
# NOT
# print(not True)

# Output

# False
# 5. Bitwise Operators

# Used for binary operations (bits).

# Operator	Meaning
# &	AND
	
# ^	XOR
# ~	NOT
# <<	Left shift
# >>	Right shift

# Example:

# print(5 & 3)

# Binary:

# 5 = 101
# 3 = 011

# Result

# 001 = 1

# Bitwise operators are mostly used in:

# low level programming

# system programming

# cryptography

# Beginners usually don't use them much.

# 6. Membership Operators

# Used to check if a value exists inside a collection.

# Operator	Meaning
# in	exists
# not in	does not exist

# Example with list

# numbers = [1,2,3,4]

# print(3 in numbers)

# Output

# True

# Example with string

# text = "Python"

# print("P" in text)

# Output

# True

# Example:

# print("Java" not in text)

# Output

# True



# 7. Identity Operators

# Used to check whether two variables refer to the same object in memory.

# Operator	             Meaning
# is	               same object
# is not	        different object

# Example:

# a = [1,2,3]
# b = a

# print(a is b)

# Output

# True

# Both point to same object in memory.

# Another example:

# a = [1,2,3]
# b = [1,2,3]

# print(a is b)

# Output

# False

# Because Python created two different objects.

# Quick Summary
# Type	Purpose
# Arithmetic	math calculations
# Comparison	compare values
# Assignment	assign values
# Logical	combine conditions
# Bitwise	binary operations
# Membership	check inside collection
# Identity	check memory object
# Simple Example Combining Operators
# age = 25
# salary = 40000

# if age > 18 and salary > 30000:
#     print("Eligible for loan")

# Operators used:

# >
# and
# One Important Thing Beginners Should Know

# Operators follow precedence (order of execution).

# Example:

# print(5 + 3 * 2)

# Output

# 11

# Because multiplication runs first.

# 3 * 2 = 6
# 5 + 6 = 11

# Use parentheses to control order.

# print((5 + 3) * 2)

# Output

# 16







------------------------------------------------------------------------------------------------------------------------------

# Operator overloading in Python means:

# The same operator can behave differently depending on the type of data it works with.

# Python automatically decides what the operator should do based on the objects involved.

# You already noticed this example:

# "chai" + "code"   # chaicode
# 5 + 4             # 9

# The + operator changes its behavior depending on the data type.

# 1. What is Operator Overloading?

# Operator overloading means:

# An operator performs different operations depending on the type of operands.

# Example:

# print(5 + 4)
# print("chai" + "code")

# Output

# 9
# chaicode

# Same operator → different behavior.

# 2. Why Python Uses Operator Overloading

# Without operator overloading we would need different functions like:

# add_numbers(5,4)
# join_strings("chai","code")

# Instead Python lets us write:

# 5 + 4
# "chai" + "code"

# This makes code clean and readable.

# 3. Example With Different Types
# Integer Addition
# a = 5
# b = 4

# print(a + b)

# Output

# 9

# Here + means numeric addition.

# String Concatenation
# a = "chai"
# b = "code"

# print(a + b)

# Output

# chaicode

# Here + means string concatenation.

# List Concatenation
# a = [1,2]
# b = [3,4]

# print(a + b)

# Output

# [1,2,3,4]

# Here + means combine two lists.

# Tuple Concatenation
# a = (1,2)
# b = (3,4)

# print(a + b)

# Output

# (1,2,3,4)
# 4. Multiplication Operator Overloading

# The * operator also behaves differently.

# Numeric multiplication
# print(5 * 3)

# Output

# 15
# String repetition
# print("chai" * 3)

# Output

# chaichaichai
# List repetition
# print([1,2] * 3)

# Output

# [1,2,1,2,1,2]
# 5. Python Internals (Important)

# Behind the scenes Python converts operators to special methods.

# Example:

# a + b

# Python actually runs:

# a.__add__(b)

# So:

# 5 + 4

# becomes

# (5).__add__(4)

# For strings:

# "chai".__add__("code")
# 6. Example Demonstrating This
# print(5 + 4)
# print((5).__add__(4))

# Output

# 9
# 9

# Same result.

# 7. Common Operator Methods
# Operator	Method
# +	__add__()
# -	__sub__()
# *	__mul__()
# /	__truediv__()
# ==	__eq__()
# >	__gt__()
# <	__lt__()

# Example:

# a + b → a.__add__(b)
# 8. Creating Your Own Operator Overloading

# You can define operator behavior for custom classes.

# Example:

# Without operator overloading
# class Number:
#     def __init__(self, value):
#         self.value = value

# Now create objects:

# n1 = Number(5)
# n2 = Number(4)

# If you try:

# n1 + n2

# Python will give an error.

# With Operator Overloading
# class Number:

#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):
#         return self.value + other.value

# Now:

# n1 = Number(5)
# n2 = Number(4)

# print(n1 + n2)

# Output

# 9

# You just defined how + works for your class.

# 9. Another Example (Vector Addition)

# Imagine vectors.

# (2,3) + (4,5)

# Result should be:

# (6,8)

# Python class example:

# class Vector:

#     def __init__(self,x,y):
#         self.x = x
#         self.y = y

#     def __add__(self,other):
#         return Vector(self.x + other.x , self.y + other.y)

#     def __str__(self):
#         return f"({self.x},{self.y})"

# Usage:

# v1 = Vector(2,3)
# v2 = Vector(4,5)

# print(v1 + v2)

# Output

# (6,8)
# 10. Real World Usage

# Operator overloading is heavily used in:

# NumPy
# array1 + array2
# Pandas
# df1 + df2
# PyTorch
# tensor1 + tensor2

# These libraries overload operators to make math look natural.

# 11. Important Rules

# Operator overloading does NOT change operator meaning randomly.

# It must still follow logical meaning.

# Bad example:

# 5 + 4 → "hello"

# That would break expectations.

# 12. Quick Summary

# Operator overloading means:

# Same operator
# Different behavior
# Based on object type

# Examples:

# 5 + 4 → addition
# "chai" + "code" → string join
# [1,2] + [3,4] → list merge
# "hi" * 3 → repetition

# Behind the scenes:

# a + b → a.__add__(b)
# Simple Mental Model

# Think like this:

# Operator + asks the object:

# "Hey object, how should I add?"

# Each object answers differently.

# int → numeric addition
# string → concatenate
# list → combine
# custom class → developer defines


--------------------------------------------------------------------------------------------------------------------




Operators in Python are symbols used to perform operations on values or variables.

Example:

5 + 3

Here:

5 and 3 → operands

+ → operator

So the operator tells Python what action to perform.

Think of it like:

operand  operator  operand
   5        +        3
Types of Operators in Python

Python mainly has 7 types of operators:

Arithmetic Operators

Comparison Operators

Assignment Operators

Logical Operators

Bitwise Operators

Membership Operators

Identity Operators

Let's understand each in simple words with examples.

1. Arithmetic Operators (Math Operations)

These operators perform mathematical calculations.

Operator	Meaning	Example
+	Addition	5 + 3
-	Subtraction	5 - 3
*	Multiplication	5 * 3
/	Division	10 / 2
//	Floor division	10 // 3
%	Modulus	10 % 3
**	Power	2 ** 3
Addition (+)
a = 5
b = 3

print(a + b)

Output

8
Subtraction (-)
print(10 - 4)

Output

6
Multiplication (*)
print(4 * 5)

Output

20
Division (/)
print(10 / 2)

Output

5.0

Notice division always returns float.

Floor Division (//)

Returns the integer part only.

print(10 // 3)

Output

3

Because:

10 / 3 = 3.333

Floor division removes decimal.

Modulus (%)

Returns remainder.

print(10 % 3)

Output

1

Because:

10 = 3 × 3 + 1
Exponent (**)

Power operator.

print(2 ** 3)

Output

8

Because:

2 × 2 × 2 = 8
2. Comparison Operators

These operators compare values.

They always return True or False.

Operator	Meaning
==	Equal
!=	Not equal
>	Greater than
<	Less than
>=	Greater than equal
<=	Less than equal
Example
print(5 > 3)

Output

True
print(5 == 5)

Output

True
print(5 != 3)

Output

True

Example in real program:

age = 20

if age >= 18:
    print("You can vote")
3. Assignment Operators

Assignment operators store values in variables.

Basic assignment:

x = 10

Here = assigns value.

Combined Assignment Operators
Operator	Example	Same as
+=	x += 5	x = x + 5
-=	x -= 5	x = x - 5
*=	x *= 5	x = x * 5
/=	x /= 5	x = x / 5

Example:

x = 10
x += 5

print(x)

Output

15

Another example:

x = 20
x -= 4

print(x)

Output

16
4. Logical Operators

Used when working with conditions.

Operator	Meaning
and	both conditions true
or	at least one true
not	reverses condition
AND
print(True and True)

Output

True

Example:

age = 25
salary = 50000

print(age > 18 and salary > 30000)

Output

True

Both conditions are true.

OR
print(True or False)

Output

True

Example:

print(5 > 10 or 10 > 5)

Output

True
NOT
print(not True)

Output

False
5. Bitwise Operators

Used for binary operations (bits).

Operator	Meaning
&	AND
	
^	XOR
~	NOT
<<	Left shift
>>	Right shift

Example:

print(5 & 3)

Binary:

5 = 101
3 = 011

Result

001 = 1

Bitwise operators are mostly used in:

low level programming

system programming

cryptography

Beginners usually don't use them much.

6. Membership Operators

Used to check if a value exists inside a collection.

Operator	Meaning
in	exists
not in	does not exist

Example with list

numbers = [1,2,3,4]

print(3 in numbers)

Output

True

Example with string

text = "Python"

print("P" in text)

Output

True

Example:

print("Java" not in text)

Output

True
7. Identity Operators

Used to check whether two variables refer to the same object in memory.

Operator	Meaning
is	same object
is not	different object

Example:

a = [1,2,3]
b = a

print(a is b)

Output

True

Both point to same object in memory.

Another example:

a = [1,2,3]
b = [1,2,3]

print(a is b)

Output

False

Because Python created two different objects.

Quick Summary
Type	Purpose
Arithmetic	math calculations
Comparison	compare values
Assignment	assign values
Logical	combine conditions
Bitwise	binary operations
Membership	check inside collection
Identity	check memory object
Simple Example Combining Operators
age = 25
salary = 40000

if age > 18 and salary > 30000:
    print("Eligible for loan")

Operators used:

>
and
One Important Thing Beginners Should Know

Operators follow precedence (order of execution).

Example:

print(5 + 3 * 2)

Output

11

Because multiplication runs first.

3 * 2 = 6
5 + 6 = 11

Use parentheses to control order.

print((5 + 3) * 2)

Output

16