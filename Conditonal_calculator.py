# num = input("type a number.\n")
# num = int(num)
# if num % 2 == 0:
#     print(f"{num} is an even number.")
# elif num % 5 == 0:
#     print(f"{num} is divisible by 5.")
# else:
#     print(f"{num} is an odd number.")
# print("Done.")
name= input("Enter your name\n")
print("hello ", name, "welcome to the Simple calculator")

num1 = input("please enter your first number without any commas.\n")
op = input("Please type your operator\n"
           "+: For addition\n"
           "-: For subtraction\n"
           "*: For multiplication\n"
           "/: For division\n")

num2 = input("please enter your second number without any commas.\n")
num1 = int(num1)
num2 = int(num2)

if op == "+":
     print(f"{num1} + {num2} = {num1 + num2}")
elif op == "-":
     print(f"{num1} - {num2} = {num1 - num2}")
elif op == "*":
     print(f"{num1} * {num2} = {num1 * num2}")
elif op == "/":
     print(f"{num1} / {num2} = {num1 / num2}")

