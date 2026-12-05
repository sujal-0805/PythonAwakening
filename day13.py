import random
random.seed(42)
marks = []

for i in range (10) :
    m = random.randint(0,100)
    marks.append(m)


def class_average(marks) :
    total = 0
    count = 0
    for m in marks :
        total = total+m
        count = count + 1
    average = total/count
    return average

print(marks)
print(class_average(marks))
print(sum(marks)/len(marks))
print(max(marks))
print(min(marks))
