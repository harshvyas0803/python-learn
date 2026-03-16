  Data Types (Everything in py. is treated as object)


# 1) Numeric Data Types



# ex:- x + y * z = value ??

# but in production we dont use this  above method

# prodcution level- (x+y)*z ---- parenthesis code alwyas resloves first 



# and one  more thing - 40+2.23-42.23 ->high precision is prefered but in production data types equal

# and 2(squuare) - 2**2 



Python has three main numeric types:-

# 1.1 Integer (int)

# An integer is a whole number (no decimal).

# Examples:

# age = 21
# year = 2026
# temperature = -5

# Operations:

# a = 10
# b = 3

# print(a + b)   # 13
# print(a - b)   # 7
# print(a * b)   # 30
# print(a // b)  # 3  (floor division)
# print(a % b)   # 1  (remainder)

# Key properties:

# Can be positive or negative
# Unlimited precision in Python

# Example:

# big_number = 999999999999999999999999999999


# 1.2 Float (float)

# A float represents decimal numbers.

# Example:

# price = 19.99
# pi = 3.14159
# temperature = -12.5

# Example operations:

# a = 5.5
# b = 2

# print(a + b)  # 7.5
# print(a * b)  # 11.0

# Important:
# Floats can have precision issues.

# Example:

# print(0.1 + 0.2)

# Output may be:

# 0.30000000000000004

# This happens because floats are stored in binary representation.



# 1.3 Complex Numbers (complex)

# Used mostly in scientific computing.

# Format:

# a + bj

# Example:

# x = 3 + 4j
# y = 2 + 5j

# Example operations:

# print(x + y)
# print(x * y)

# Access parts:

# print(x.real)
# print(x.imag)


# In python  -2 ** 100 - is very easily well excuted,but in other language its very difficuilt (no accurate value)

-------------------------------------------------------------------------------------------------

                                 # 2. String (str)

# A string is text.

# Example:

# name = "Harsh"
# city = "Vadodara"
# message = "Hello World"

# Strings can use:

# "double quotes"
# 'single quotes'
# """multi line"""

# Example:

# paragraph = """Python is easy
# to learn."""
# String Operations

# Concatenation:

# first = "Hello"
# second = "World"

# print(first + " " + second)

# Output:

# Hello World

# Repetition:

# print("Hi " * 3)

# Output:

# Hi Hi Hi
# String Indexing

# Each character has a position.

# Example:

# name = "Harsh"

# Positions:

# H a r s h
# 0 1 2 3 4

# Example:

# print(name[0])  # H
# print(name[2])  # r

# Negative indexing:

# H a r s h
# -5 -4 -3 -2 -1

# Example:

# print(name[-1])  # h
# String Slicing

# Extract part of a string.

# name = "Harsh Vyas"

# print(name[0:5])   # Harsh
# print(name[6:10])  # Vyas

# Format:

# [start:end]
# Useful String Methods

# Uppercase:

# name.upper()

# Lowercase:

# name.lower()

# Replace:

# text = "Hello world"
# print(text.replace("world", "Python"))

# Split:

# sentence = "Python is powerful"
# print(sentence.split())

# Output:

# ['Python', 'is', 'powerful']

Strings - Slicing/dicing
 


-------------------------------------------------------------------------------------------------

#  Boolean (bool)

# Boolean represents True or False.

# Example:

# is_logged_in = True
# is_admin = False

# Used in conditions.

# Example:

# age = 18

# print(age > 16)

# Output:

# True

# Example with if:

# is_raining = True

# if is_raining:
#     print("Take an umbrella")
    
-----------------------------------------------------------------------------------------
      
#  List (list) - (ordered and mutable)

# A list stores multiple items.

# Example:

# fruits = ["apple", "banana", "mango"]
# numbers = [1, 2, 3, 4]
# mixed = ["Harsh", 21, True]

# Lists are ordered and mutable.

# Access elements
# fruits = ["apple", "banana", "mango"]

# print(fruits[0])
# print(fruits[1])
# Modify list
# fruits[1] = "orange"

# Result:

# ['apple', 'orange', 'mango']
# List methods

# Add element:

# fruits.append("grapes")

# Insert element:

# fruits.insert(1, "kiwi")

# Remove element:

# fruits.remove("apple")

# Length:

# len(fruits)


#3. Major Difference Between Array and List:-
# | Feature    | Python List               | Traditional Array  |
# | ---------- | ------------------------- | ------------------ |
# | Data types | Can store different types | Same type only     |
# | Size       | Dynamic (can grow/shrink) | Fixed              |
# | Built-in   | Yes                       | No (needs modules) |


# Exampl]
# print(data)e of mixed data types in a list:

# data = [10, "Harsh", 3.14, True

# Output:

# [10, 'Harsh', 3.14, True]

# Arrays cannot do this in most languages.

# 4. Real Python Array (Less Common)

# Python actually has a module called array.

# Example:

# import array

# arr = array.array('i', [1,2,3,4])
# print(arr)

# But developers rarely use this.

# Instead they use:

# list (most common)

# NumPy arrays for data science.


# Simple Way to Remember

# Think like this:

# Python List ≈ Dynamic Array

# Example:

# fruits = ["apple", "banana", "mango"]

# print(fruits[1])

# Output:
# banana


# 6. Key List Operations

# Create list:

# a = [1,2,3]

# Add item:

# a.append(4)

# Remove item:

# a.remove(2)

# Length:

# len(a)

# ✅ Conclusion

# You are partially right.

# A list is not exactly an array

# But it works like a flexible (dynamic) array in Python

# So beginners usually treat lists as arrays.

-----------------------------------------------------------------------------------------------------------
# 5. Tuple (tuple)

# Similar to a list but immutable.

# Example:

# coordinates = (10, 20)
# rgb = (255, 0, 0)

# Cannot modify:

# coordinates[0] = 15

# Error.

# Used when data should not change.

# Example uses:

# coordinates

# database records

# constant values
---------------------------------------------------------------------------------------------------------------

# 6. Set (set)

# A set stores unique elements.

# Example:

# numbers = {1, 2, 3, 4}

# Duplicates removed:

# nums = {1, 2, 2, 3, 3}

# print(nums)

# Output:

# {1,2,3}
# Set operations

# Union:

# a = {1,2,3}
# b = {3,4,5}

# print(a | b)

# Intersection:

# print(a & b)

# Difference:

# print(a - b)

# Sets are used heavily in data analysis and algorithms.
------------------------------------------------------------------------------------------------------------------------
# 7. Dictionary (dict)

# A dictionary stores key-value pairs.

# Example:

# person = {
#     "name": "Harsh",
#     "age": 21,
#     "city": "Vadodara"
# }

# Access value:

# print(person["name"])

# Output:

# Harsh
# Modify dictionary

# Add key:

# person["job"] = "Developer"

# Update value:

# person["age"] = 22
# Loop through dictionary
# for key, value in person.items():
#     print(key, value)
    
-------------------------------------------------------------------------------------------------
    
# 8. None Type (NoneType)

# Represents no value.

# Example:

# result = None

# Used when something has no value yet.

# Example:

# user = None

# if user is None:
#     print("No user logged in")

--------------------------------------------------------------------------------------------------   
    
# 9. Type Checking

# You can check a variable type using type().

# Example:

# a = 10
# print(type(a))

# Output:

# <class 'int'>

# Example:

# print(type("hello"))
# print(type([1,2,3]))
# print(type(True))
# 10. Type Conversion

# Convert between types.

# String → int

# x = "10"
# y = int(x)

# Int → float

# a = 5
# b = float(a)

# List → set

# nums = [1,1,2,3]
# print(set(nums))
# Quick Summary
# Type	Example	Description
# int	10	whole numbers
# float	3.14	decimal numbers
# complex	3+4j	complex numbers
# str	"hello"	text
# bool	True	logical values
# list	[1,2,3]	ordered mutable collection
# tuple	(1,2,3)	ordered immutable collection
# set	{1,2,3}	unique elements
# dict	{"a":1}	key-value pairs
# None	None	no value



-----------------------------------------------------------------------



#strong Python understanding:-

# 1️⃣ Mutable vs Immutable Types (VERY IMPORTANT)

# Python data types fall into two categories.

# Immutable (cannot change)

# int

# float

# bool

# str

# tuple

# Example:

# x = 5
# x = 10

# Python did not modify 5.
# It created a new object (10) and made x point to it.

# Example with string:

# name = "Harsh"
# name.upper()

# This does not change the original string.

# Correct usage:

# name = name.upper()

-------------------------------
# Mutable (can change)

# list

# dict

# set

# Example:

# numbers = [1,2,3]
# numbers.append(4)

# The same object changed.

# 2️⃣ Everything in Python is an Object

# Python is fully object-oriented.

# Example:

# x = 10

# This actually means:

# variable → reference → object in memory

# You can see the memory id:

# x = 10
# print(id(x))


--------------------------------------------------
# 3️⃣ Dynamic Typing

# Python does not require declaring types.

# Example:

# x = 10
# x = "Harsh"
# x = 3.14

# The same variable can store different types.

# This is called:

# Dynamic typing

--------------------------------------------------------------------------------------------

# 4️⃣ Python Data Structure Hierarchy

# Important classification:

# Data Types
# │
# ├── Numeric
# │   ├── int
# │   ├── float
# │   └── complex
# │
# ├── Sequence Types
# │   ├── str
# │   ├── list
# │   └── tuple
# │
# ├── Set Types
# │   └── set
# │
# ├── Mapping Type
# │   └── dict
# │
# └── Special Type
#     └── NoneType

# This classification is important for interviews and deep understanding.

# 5️⃣ Python Data Structures vs Data Types

# Another subtle concept.

# Data Types

# Primitive objects.

# Examples:

# int
# float
# bool
# str
# Data Structures

# Used to store collections of data.

# Examples:

# list
# tuple
# set
# dict

# 6️⃣ One Thing Missing in Your Notes

# You should also learn frozenset.

# Example:

# a = frozenset([1,2,3])

# This is like a set but immutable.

# Used rarely but part of Python.



--------------------------------------------------------

# 1️⃣ range() Type

# Used heavily in loops.

# Example:

# r = range(5)
# print(list(r))

# Output

# [0,1,2,3,4]

# 2️⃣ bytes and bytearray

# Used in networking and low-level programming.

# Example:

# b = bytes([65,66,67])
# print(b)

# Output

# b'ABC'

# Not required for beginners but good to know.

# 3️⃣ frozenset (you already mentioned)

# Example:

# a = frozenset([1,2,3])

# Key point:

# set → mutable
# frozenset → immutable


4️⃣ Python Type Hierarchy (Advanced)

This is deeper but powerful.

object
│
├── numbers
│   ├── int
│   ├── float
│   └── complex
│
├── sequence
│   ├── str
│   ├── list
│   └── tuple
│
├── mapping
│   └── dict
│
└── set
    ├── set
    └── frozenset

-------------------------------------------------------------------------------------------

7️⃣ Real Python Developer Level Knowledge

Once you understand data types, the next important topics are:
  
  functions
  modules
  classes
  file

1️⃣ Operators

+ - * / // %
== != > <
and or not

2️⃣ Control flow

if
elif
else

3️⃣ Loops

for
while

4️⃣ Functions

def
return
arguments

5️⃣ List comprehensions

6️⃣ Modules and packages

7️⃣ Exception handling


 advance concepts from video-decorators,generators,Iterators,MetaProgramming
