def stats(nums) :
    return min(nums) , max(nums) , sum(nums)/len(nums)

nums = [4,9,2,7]
result = stats(nums)
small , large , average = result

print(f"{small},{large},{average}")
