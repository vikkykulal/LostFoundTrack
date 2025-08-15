# def maxValue(i,high,nums):
#     if i==len(nums):
#         return high
#     high = max(high,nums[i])
#     return maxValue(i+1,high,nums)

# print(maxValue(0,float('-inf'),[0,1,4,5,7,8,2,9]))


def maxValue(list):
    if len(list)==1:
        return list[0]
    return max(list[0],maxValue(list[1:]))

print(maxValue([0,1,4,5,7,8,2,9])) 