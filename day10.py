students = [ { "name" : "Sujal" , "marks" : 101 },
             { "name" : "Virendra" , "marks" : 98 },
             { "name" : "Tushar" , "marks" : 96 },
             { "name" : "Mahi" , "marks" : 101 }
           ]
topper_marks = 0
top_student = 0
for s in students :
    print(s["name"] , "->" , s["marks"] )
    if( topper_marks <= s["marks"] ):
        topper_marks = s["marks"]
        top_student = s
print("Topper :" , top_student["name"] , "->" , top_student["marks"])


def class_average(students):
    total = 0
    for s in students :
        total += s["marks"]
    average = total/len(students)
    return average
average = class_average(students)
def above_average(students):
    picked = []
    for s in students:
        if(s["marks"] > class_average(students) ):
            picked.append(s["name"])
    return picked

print(average)
print(above_average(students))
