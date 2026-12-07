def positive_sum(numbers):
    return sum(number for number in numbers if number > 0)


def negative_sum(numbers):
    return sum(number for number in numbers if number < 0)


count = int(input("How many integers will you enter? "))
numbers = []

for index in range(count):
    numbers.append(int(input(f"Enter integer {index + 1}: ")))

print(f"Sum of positive integers: {positive_sum(numbers)}")
print(f"Sum of negative integers: {negative_sum(numbers)}")