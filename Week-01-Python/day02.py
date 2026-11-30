# """Problem: ATM PIN Verification
# Problem Statement:

# Write a Python program that asks the user to enter an ATM PIN.

# Requirements:
# 1. Store the correct PIN.
# 2. Allow the user a maximum of 3 attempts.
# 3. If the PIN is correct, display "Login Successful".
# 4. If the PIN is incorrect, display "Incorrect PIN".
# 5. If all 3 attempts fail, display "Account Temporarily Locked"."""

correct_pin = 1234
attempts = 0

while attempts < 3:

    entered_pin = int(input("Enter ATM PIN: "))

    if entered_pin == correct_pin:
        print("Login Successful")
        break

    else:
        print("Incorrect PIN")
        attempts += 1

if attempts == 3:
    print("Account Temporarily Locked")
