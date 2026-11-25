# Check Even or Odd Number

num = 10

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


#  Find the Largest of Three Numbers

a = 10
b = 25
c = 15

if a > b and a > c:
    print("Largest Number:", a)
elif b > a and b > c:
    print("Largest Number:", b)
else:
    print("Largest Number:", c)


#  Check Leap Year

year = 2024

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


#  Print Multiplication Table

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


#  Find Factorial of a Number

num = 5
factorial = 1

for i in range(1, num + 1):
    factorial = factorial * i

print("Factorial:", factorial)
