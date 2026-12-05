marks = []

with open("marks.txt") as f :
    for line in f :
        marks.append(int(line.strip()))

def class_average(marks) :
    total = 0
    count = 0
    for m in marks :
        total = total+ m
        count = count + 1
    average = total/count
    return average

print(marks)
print(class_average(marks))
