def luwi_kenti(ricxvi):
    if ricxvi % 2 == 0:
        return True
    else:
        return False
    

def meore(nums):
    sum = 0
    for i in nums:
        sum += i
    return sum

print(luwi_kenti(8))
print(meore([1, 2, 3, 4]))