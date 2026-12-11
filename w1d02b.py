def has_duplicates(items) :
    x = set(items)
    if (len(x) < len(items)) :
         return True
    else :
         return False

items1 = [1, 2, 3]
items2 = [1, 2, 2]
items3 = []

print(has_duplicates(items1))
print(has_duplicates(items2))
print(has_duplicates(items3))

