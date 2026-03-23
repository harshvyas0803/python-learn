                                          Loops
                                          

# Loops allow a program to repeat a block of code multiple times automatically.

# Without loops, you would have to write the same code again and again.

# Example without a loop:

# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")
# print("Hello")

# This is inefficient. A loop lets us do it like this:

# for i in range(5):
#     print("Hello")

# Output:

# Hello
# Hello
# Hello
# Hello
# Hello

# So in simple terms:

# A loop repeats code until a condition is met.

# Types of Loops in Python

# Python mainly has two loops:

# for loop

# while loop

# 1. for Loop

# A for loop is used when you know how many times you want to repeat something.

# Syntax
# for variable in sequence:
#     code_to_repeat

# Example:

# for i in range(5):
#     print(i)

# Output:

# 0
# 1
# 2
# 3
# 4

# Explanation:

# range(5) produces numbers:

# 0 1 2 3 4

# The loop runs once for each number.

# Understanding range()

# range() generates numbers.

# Example
# range(5)

# Produces:

# 0 1 2 3 4

# Example:

# for i in range(5):
#     print(i)
# range(start, stop)
# for i in range(2,6):
#     print(i)

# Output:

# 2
# 3
# 4
# 5
# range(start, stop, step)
# for i in range(1,10,2):
#     print(i)

# Output:

# 1
# 3
# 5
# 7
# 9

# Explanation:

# start = 1
# step = 2
# Looping Through a List
# fruits = ["apple","banana","mango"]

# for fruit in fruits:
#     print(fruit)

# Output:

# apple
# banana
# mango

# The loop runs once for each item.

# Looping Through a String
# for letter in "Python":
#     print(letter)

# Output:

# P
# y
# t
# h
# o
# n

# Each character is accessed one by one.

# Using len() with loops
# fruits = ["apple","banana","mango"]

# for i in range(len(fruits)):
#     print(fruits[i])

# Output:

# apple
# banana
# mango
# 2. while Loop

# A while loop runs as long as a condition is True.

# Syntax
# while condition:
#     code
# Example
# i = 1

# while i <= 5:
#     print(i)
#     i += 1

# Output:

# 1
# 2
# 3
# 4
# 5

# Explanation:

# i starts at 1
# loop runs until i <= 5

# Each time:

# i = i + 1
# Infinite Loop

# If the condition never becomes False, the loop runs forever.

# Example:

# while True:
#     print("Hello")

# This runs forever.

# To stop it manually:

# Ctrl + C
# break Statement

# break stops the loop immediately.

# Example:

# for i in range(10):

#     if i == 5:
#         break

#     print(i)

# Output:

# 0
# 1
# 2
# 3
# 4

# When i == 5, the loop stops.

# continue Statement

# continue skips the current iteration.

# Example:

# for i in range(5):

#     if i == 2:
#         continue

#     print(i)

# Output:

# 0
# 1
# 3
# 4

# Number 2 is skipped.

# pass Statement in Loops

# Used when a loop must exist but no code is written yet.

# Example:

# for i in range(5):
#     pass

# The loop runs but does nothing.

# Nested Loops

# A loop inside another loop.

# Example:

# for i in range(3):
#     for j in range(2):
#         print(i,j)

# Output:

# 0 0
# 0 1
# 1 0
# 1 1
# 2 0
# 2 1

# Explanation:

# Outer loop runs 3 times.
# Inner loop runs 2 times each cycle.

# Total iterations:

# 3 × 2 = 6
# Practical Example
# Print multiplication table
# num = 5

# for i in range(1,11):
#     print(num * i)

# Output:

# 5
# 10
# 15
# 20
# 25
# 30
# 35
# 40
# 45
# 50
# Example: Find even numbers
# for i in range(10):

#     if i % 2 == 0:
#         print(i)

# Output:

# 0
# 2
# 4
# 6
# 8
# Loop with else

# Python loops can have an else.

# Example:

# for i in range(5):
#     print(i)
# else:
#     print("Loop finished")

# Output:

# 0
# 1
# 2
# 3
# 4
# Loop finished

# The else runs after the loop completes normally.

# When to Use Each Loop
# Loop	When to Use
# for loop	when you know the number of iterations
# while loop	when you don't know how many times

# Example:

# for → iterate list, range, string
# while → wait for condition
# Common Beginner Mistake

# Forgetting to update the variable in a while loop.

# ❌ Wrong

# i = 1

# while i <= 5:
#     print(i)

# This creates infinite loop.

# ✔ Correct

# i = 1

# while i <= 5:
#     print(i)
#     i += 1


# Quick Summary 

#  Loop    	       Purpose

#  for	    -    iterate through sequences
#  while    -  	 run until condition becomes False
#  break	-       stop loop
#  continue	 -     skip iteration
#  pass      -  	placeholder
