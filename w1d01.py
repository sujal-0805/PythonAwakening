def pass_average(marks):
    total = 0
    count = 0
    for m in marks:
        if m >= 50:
            total += m
            count += 1
    if(count == 0) :
        return 0
    else :
        return total/count


print(pass_average([50, 70, 30]))
print(pass_average([10, 20]))
print(pass_average([90]))
