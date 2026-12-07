def is_positive(number):
    return number > 0


number = int(input("Enter an integer: "))

if is_positive(number):
    print(f"{number} is positive")
else:
    print(f"{number} is not positive")