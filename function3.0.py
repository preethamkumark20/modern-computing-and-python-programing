def factorial(number):
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result


number = int(input("Enter a positive integer: "))
while number <= 0:
    number = int(input("Please enter a positive integer: "))

print(f"The factorial of {number} is {factorial(number)}") 