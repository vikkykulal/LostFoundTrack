# def secureRob(house_values,index=0):
#     if index >= len(house_values):return 0
#     current = house_values[index]+secureRob(house_values,index+2)
#     skip_current = secureRob(house_values,index+1)
#     return max(current,skip_current)
# print(secureRob([500,100,300,400,200]))

class Solution:
    def longestConsecutive(self, nums):
        nums.sort()
        lst=list(set(nums))
        print(lst)
        i=0
        count=1
        clst=[]
        while i<len(lst)-1:
            if lst[i]+1==lst[i+1]:
                count+=1
                i+=1
            else:
                clst.append(count)
                count=0
                i+=1
                print(clst)
        clst.append(count)
        return max(clst)
nums=[0,-1]
print(Solution().longestConsecutive(nums))