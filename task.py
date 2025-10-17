print("=" * 60)
print("              PYTHON PROGRAMMING TASKS")
print("=" * 60)

# Task 1: Arithmetic Operations
print("\n" + "=" * 40)
print("TASK 1: Arithmetic Operations")
print("=" * 40)
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"\nResults for {num1} and {num2}:")
print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
if num2 != 0:
    print(f"Quotient: {num1 / num2}")
    print(f"Remainder: {num1 % num2}")
else:
    print("Quotient: Cannot divide by zero!")
    print("Remainder: Cannot divide by zero!")

# Task 2: Number Comparison
print("\n" + "=" * 40)
print("TASK 2: Number Comparison")
print("=" * 40)
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print(f"{a} is GREATER than {b}")
elif a < b:
    print(f"{a} is LESS than {b}")
else:
    print(f"{a} is EQUAL to {b}")

# Task 3: Swap using Arithmetic Operators
print("\n" + "=" * 40)
print("TASK 3: Swap using Arithmetic Operators")
print("=" * 40)
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print(f"Before swap: x = {x}, y = {y}")

# Swap using addition and subtraction
x = x + y
y = x - y
x = x - y
print(f"After swap: x = {x}, y = {y}")

# Task 4: Leap Year Check
print("\n" + "=" * 40)
print("TASK 4: Leap Year Check")
print("=" * 40)
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a LEAP YEAR")
else:
    print(f"{year} is NOT a leap year")

# Task 5: Largest of Three Numbers
print("\n" + "=" * 40)
print("TASK 5: Largest of Three Numbers")
print("=" * 40)
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))

if n1 >= n2 and n1 >= n3:
    largest = n1
elif n2 >= n1 and n2 >= n3:
    largest = n2
else:
    largest = n3
print(f"The largest number is: {largest}")

# Task 6: Area of Circle
print("\n" + "=" * 40)
print("TASK 6: Area of Circle")
print("=" * 40)
radius = float(input("Enter radius of circle: "))
area = 3.14 * radius ** 2
print(f"Area of circle with radius {radius} = {area:.2f}")

# Task 7: Positive, Negative or Zero
print("\n" + "=" * 40)
print("TASK 7: Positive, Negative or Zero")
print("=" * 40)
number = float(input("Enter a number: "))

if number > 0:
    print(f"{number} is POSITIVE")
elif number < 0:
    print(f"{number} is NEGATIVE")
else:
    print("The number is ZERO")

# Task 8: Voting Eligibility
print("\n" + "=" * 40)
print("TASK 8: Voting Eligibility")
print("=" * 40)
age = int(input("Enter your age: "))

if age >= 18:
    print("You are ELIGIBLE to vote!")
else:
    print(f"You are NOT eligible to vote. Come back in {18 - age} years.")

# Task 9: Grade Calculator
print("\n" + "=" * 40)
print("TASK 9: Grade Calculator")
print("=" * 40)
marks = float(input("Enter your marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "Fail"

print(f"Marks: {marks} | Grade: {grade}")

# Task 10: Simple ATM
print("\n" + "=" * 40)
print("TASK 10: Simple ATM")
print("=" * 40)
balance = 5000
print(f"Current balance: ${balance}")

withdraw = float(input("Enter amount to withdraw: $"))

if withdraw > balance:
    print("❌ Insufficient funds!")
else:
    balance -= withdraw
    print(f"✅ Withdrawal successful!")
    print(f"Remaining balance: ${balance}")

# Task 11: Divisibility Check
print("\n" + "=" * 40)
print("TASK 11: Divisibility Check")
print("=" * 40)
num = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by BOTH 5 and 11")
elif num % 5 == 0:
    print(f"{num} is divisible by 5 only")
elif num % 11 == 0:
    print(f"{num} is divisible by 11 only")
else:
    print(f"{num} is NOT divisible by 5 or 11")

# Task 12: Vowel or Consonant
print("\n" + "=" * 40)
print("TASK 12: Vowel or Consonant")
print("=" * 40)
char = input("Enter a single character: ").lower()

if len(char) == 1 and char.isalpha():
    if char in 'aeiou':
        print(f"'{char}' is a VOWEL")
    else:
        print(f"'{char}' is a CONSONANT")
else:
    print("Please enter a single alphabetical character!")

# Task 13: Ternary Even/Odd
print("\n" + "=" * 40)
print("TASK 13: Ternary Even/Odd")
print("=" * 40)
num = int(input("Enter a number: "))
print("Even" if num % 2 == 0 else "Odd")

print("\n" + "=" * 60)
print("              ALL TASKS COMPLETED!")
print("=" * 60)