def calculate_average(numbers):
    total = 0
    average = 0
    for m in numbers:
         total = total + m
    average = total / len(numbers)
    return average

marks = [72,85,90,64,78]
x = calculate_average(marks)
print(x)
