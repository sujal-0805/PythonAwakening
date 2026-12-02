students = [ { "name" : "Sujal" , "marks" : 100 },
             { "name" : "Virendra" , "marks" : 100 },
             { "name" : "Tushar" , "marks" : 100 },
             { "name" : "Mahi" , "marks" : 101 }
           ]
topper_marks = 0
top_student = 0
for s in students :
    print(s["name"] , "->" , s["marks"] )
    if( topper_marks < s["marks"] ):
        topper = s["marks"]
        top_student = s
print("Topper :" , top_student["name"] , "->" , top_student["marks"])
