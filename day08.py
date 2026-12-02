student = { "name" : "Sandy" , "age" : 20 , "marks" : 99 }
print (student["name"])
student["marks"] = 100
student["city"] = "Jaipur"

for key in student:
    print(key, "->" , student[key])
