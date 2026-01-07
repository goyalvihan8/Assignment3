def factorial(number):
    if number == 0:
        return 1
    else:
        return number * factorial(number - 1)

num=int(input("Enter the number: "))
print(f"Factorial of {num} is: {factorial(num)}")