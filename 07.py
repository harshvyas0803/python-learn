input() is the standard way to take data from the user through the keyboard while the program is running.

Think of it as:

Program asks → User types → Python receives the value



1. Basic Syntax of input()

input("message shown to user")

Example:

name = input("Enter your name: ")
print(name)

Execution:

Enter your name: Harsh
Harsh

Explanation:

Part	Meaning
input()	waits for user input
"Enter your name:"	message shown to user
name	variable storing the input
2. Important Rule (Very Important)

input() always returns a STRING.

Even if the user types a number.

Example:

age = input("Enter age: ")
print(type(age))

Input:

Enter age: 20

Output:

<class 'str'>

So Python treats 20 as "20".

3. Taking Integer Input

To convert the input into a number:

age = int(input("Enter age: "))
print(age)

Input:

Enter age: 21

Output:

21

Explanation:

Function	Purpose
int()	converts string → integer
float()	converts string → decimal number
4. Taking Float Input

Example:

price = float(input("Enter price: "))
print(price)

Input:

Enter price: 45.7

Output:

45.7
5. Input Without Message

You can also write:

name = input()

Execution:

Harsh

But this is not recommended because the user won't know what to type.

Better:

name = input("Enter name: ")
6. Multiple Inputs

Example: taking two numbers.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)

Input:

Enter first number: 10
Enter second number: 20

Output:

30
7. Taking Multiple Inputs in One Line

Example:

a, b = input("Enter two numbers: ").split()

print(a)
print(b)

Input:

10 20

Output:

10
20

But these are still strings.

To convert them to integers:

a, b = map(int, input("Enter two numbers: ").split())

print(a + b)

Input:

10 20

Output:

30

Explanation:

Function	Work
split()	separates values
map()	applies conversion
8. Input as List

Example:

numbers = list(map(int, input("Enter numbers: ").split()))
print(numbers)

Input:

1 2 3 4 5

Output:

[1, 2, 3, 4, 5]

Explanation flow:

User types → "1 2 3 4 5"
split() → ['1','2','3','4','5']
map(int) → convert to numbers
list() → make list
9. Using input() in Loops

Example:

for i in range(3):
    name = input("Enter name: ")
    print("Hello", name)

Execution:

Enter name: Harsh
Hello Harsh
Enter name: Rahul
Hello Rahul
Enter name: Aman
Hello Aman
10. Input for Boolean

Example:

value = input("Enter True or False: ")
print(value)

Output is still a string.

True

To convert:

value = input("Enter True or False: ") == "True"
print(value)
11. Input Errors (Common Beginner Mistake)

Example:

age = input("Enter age: ")
print(age + 5)

Input:

20

Error:

TypeError

Because:

"20" + 5 ❌

Correct:

age = int(input("Enter age: "))
print(age + 5)
12. Real Small Program Example

Addition calculator.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum = a + b

print("Sum is:", sum)

Run:

Enter first number: 7
Enter second number: 8
Sum is: 15
13. Flow of input() Internally
User types value
        ↓
Python reads keyboard input
        ↓
Stores as string
        ↓
Program continues
14. Summary
Concept	Meaning
input()	takes user input
Return type	always string
int()	convert to integer
float()	convert to decimal
split()	separate multiple values
map()	apply function to values

15. Most Common Pattern (Important)

You will see this everywhere in Python problems:

Single number:

n = int(input())

Multiple numbers:

a, b = map(int, input().split())

List input:

arr = list(map(int, input().split()))