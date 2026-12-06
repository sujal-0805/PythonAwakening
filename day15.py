
def read_marks(filename) :
    marks = []
    try :
        with open(filename) as f :
            for line in f :
                line = line.strip()
                if line == "" :
                    continue
                try :
                    marks.append(int(line))
                except ValueError :
                    print("Skipping bad line : " , line)
    except FileNotFoundError :
        print("No file found")

    return marks

def class_average(marks) :
    total = 0
    count = 0
    for m in marks :
        total = total+ m
        count = count + 1
    average = total/count
    return average
print(read_marks("messy.txt"))
print(class_average(read_marks("messy.txt")))
print(read_marks("nofile.txt"))
