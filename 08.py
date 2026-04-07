
#     Key rule (VERY IMPORTANT)

# 👉 Use ONLY ONE of these:

# Option A (no inner loop)
# "*" * i
# Option B (with inner loop)
# print("*", end="")





👉 Python is NOT strictly pass-by-value or pass-by-reference

👉 It is:

Pass by object reference (or “pass by assignment”)

🧠 What does that mean?

👉 Function gets a reference to the object, not a copy
👉 But behavior depends on mutable vs immutable

🔥 1. Immutable (acts like pass by value)

Examples:

int
float
str
tuple
Example:
def change(x):
    x = x + 10

a = 5
change(a)
print(a)

👉 Output:

5

👉 Why?

x gets value 5
x = x + 10 creates new object
original a unchanged
🔥 2. Mutable (acts like pass by reference)

Examples:

list
dict
set
Example:
def change(lst):
    lst.append(100)

nums = [1, 2, 3]
change(nums)
print(nums)

👉 Output:

[1, 2, 3, 100]

👉 Why?

lst refers to same list
.append() modifies original object
⚠️ VERY IMPORTANT TRICK CASE
def change(lst):
    lst = [100, 200]

nums = [1, 2, 3]
change(nums)
print(nums)

👉 Output:

[1, 2, 3]

👉 Why?

lst = [...] creates new list
does NOT affect original
🧠 Summary Table
Type	Behavior
int, str	behaves like pass by value
list, dict	behaves like pass by reference

reassignment	does NOT affect original
🧠 Your project example
def add_expense(expenses):
    expenses.append(expense)

👉 Why it works?

Because:

expenses = list (mutable)
.append() modifies original
🔥 Final mental model

👉 Python passes:

reference to object

👉 But:

modify object → changes reflect ✅
reassign variable → no effect ❌
🚀 Interview-level answer

If asked:

👉 “Python pass by value or reference?”

Say:

Python uses pass by object reference. Mutable objects can be modified inside functions, while immutable objects behave like pass-by-value.
