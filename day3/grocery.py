# def groceryBil(bill):
#     if not bill:
#         return 0
#     return bill[0]+groceryBil(bill[1:])
# print(groceryBil([900,20,450,210,60]))

class Solution:
    def productExceptSelf(self, nums):
        p=1
        res=[]
        curr=1
        prev=0
        while nums:
            p=nums[curr]*nums[prev]
            p=p//nums[curr]
            curr+=1
            prev+=1
            res.append(p)
        return res
print(Solution().productExceptSelf([1,2,3,4]))