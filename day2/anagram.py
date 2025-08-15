# def group_anagram(strs):
#     anagram_group = {}
#     for s in strs:
#         key=''.join(sorted(s))
#         print(key)
#         if key not in anagram_group:
#             anagram_group[key] = []
#             print(anagram_group)
#         anagram_group[key].append(s)
#     return list(anagram_group.values())
# print(group_anagram(["eat","tea","tan","ate"]))
    

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         # countS,countT={},{}
#         s = sorted(s)
#         t = sorted(t)
#         if len(s)!=len(t):
#             return False
#         # for index in range(len(s)):
#         #     countS[s[index]] = 1+countS.get(s[index],0)
#         #     countT[t[index]] = 1+countT.get(t[index],0)
#         if s==t:
#             return True
#         else:
#             return False
#         # for index in range(len(s)):
#         #     if s[index] in countS:
#         #         countS[s[index]] += 1
#         #     else:countS[s[index]] = 1
#         #     if t[index] in countT:
#         #         countT[t[index]] += 1
#         #     else:countT[t[index]] = 1
#         # return countS==countT

# print(Solution().isAnagram("anagram", "nagaram"))
# print(Solution().isAnagram("rat", "car"))

# class Solution:
#     def twoSum(self, nums,target):
#         temp = {}
#         for index,value in enumerate(nums):
#             diff = target-value
#             if diff in temp:
#                 return [temp[diff],index]
#             temp[value] = index
# print(Solution().twoSum([2,7,11,15],9))
# print(Solution().twoSum([3,2,4],6))

# class Solution:

#     def encode(self, strs):
#         res=""
#         for value in strs:
#             res += str(len(value))+"#"+value
#         return res
#     def decode(self, s):  #"4#leet4#code4#love3#you"
#         res = []
#         i=0
#         while i<len(s):
#             j=i
#             while s[j]!='#':
#                 j+=1
#             length=int(s[i:j])
#             print(i,j,length)
#             i=j+1
#             j=i+length
#             res.append(s[i:j])
#             i=j
#         return res
# print(Solution().decode(Solution().encode(["leet","code","love","you"])))