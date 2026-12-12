# machine
# learning
# gninrael enihcam
# mcielann

text = "machine learning"

print(text[:7])
print(text[-8:])
print(text[::-1])
print(text[::2])


# 50,60,70
# 90,100
# 60,70,80,90
# 100,90,80,70,60,50

scores = [50, 60, 70, 80, 90, 100]

print(scores[:3])
print(scores[-2:])
print(scores[1:5])
print(scores[::-1])


def middle(items) :
    return items[1:-1]

print(middle([1, 2, 3, 4, 5]))
print(middle([1, 2]))
print(middle([]))
