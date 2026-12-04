count = 0
x = 100
while x>=1 :
    x=x/2
    count = count + 1

print(count)
print(x)

def ask_marks() :
    while True:
        try :
            marks = int(input("Enter Marks: "))
            if 0<=marks and  marks <=100 :
                return marks
        except ValueError :
            print("That was not a number")
print(ask_marks())
