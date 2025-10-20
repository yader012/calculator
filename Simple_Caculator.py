"""
Filename: simple_calculator.py
Author: <Reyes-Calero, Yader>
Created: <08/28/2025>
Instructor: Holtslander
"""

name= input("Enter your name\n")
print("hello ", name, "welcome to the Simple calculator")

num1 = input("please enter your first number without any commas.\n")
num2 = input("please enter your second number without any commas.\n")

num1 = int(num1)
num2 = int(num2)

print(f"{num1} + {num2} = {num1 + num2}")

print(f"{num1} - {num2} = {num1 - num2}")

print(f"{num1} * {num2} = {num1 * num2}")

print(f"{num1} / {num2} = {num1 / num2}")
