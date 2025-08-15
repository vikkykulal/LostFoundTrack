def kaden(nums):
    poss=[0]*(len(nums))
    poss[0]=nums[0]
    for index in range(len(nums)):
        poss[index]=max(poss[index],poss[index-1]+nums[index])
    return max(poss)
print(kaden([-2,1,-3,4,-1,2,1,-5,4]))
print(kaden([5,3,-3,4,-1,2,1,-5,4]))