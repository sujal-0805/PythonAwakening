students =[{"name": "Sandy", "marks": 1}, {"name": "Virendra", "marks": 2}, {"name": "Tushar", "marks": 3}]
st = []


def longest_name(students) :
    longest_nam = ""
    for s in students :

        if(len(s["name"]) > len(longest_nam)) :
            longest_nam = s["name"]
    if(longest_nam == "") :
        return None
    else :
        return longest_nam

print(longest_name(students))
print(longest_name(st))
