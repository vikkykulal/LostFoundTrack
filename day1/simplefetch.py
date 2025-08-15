# experts=[
#     {
#         "expertid" : 123,
#         "ctc" : 4,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 9,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 13,
#         "ctc" : 6,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 9,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 23,
#         "ctc" : 4,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 56,
#         "ctc" : 7,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 123,
#         "ctc" : 5,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 3,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 123,
#         "ctc" : 4,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 2,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 123,
#         "ctc" : 3,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 1,
#         "role" : "projectmanager"
#     },
#     {
#         "expertid" : 123,
#         "ctc" : 4,
#         "role" : "developer"
#     },
#     {
#         "expertid" : 456,
#         "ctc" : 8,
#         "role" : "projectmanager"
#     }
# ]

# #fetch ctc b/w 4-9
# def fetchByCTC():
#     for expert in experts:
#         if expert["ctc"] >= 4 and expert["ctc"] <=9:print(expert)

# fetchByCTC()

# def fetchd(role):
#     for expert in experts:
#         if expert['role'].startswith(role):print(expert)

# fetchd('p')
# """
# def fetchmax():
#     FM = experts[0] 
#     SM = experts[0]
#     for expert in experts:
#         if expert["ctc"] >= FM['ctc']:
#             SM=FM
#             FM=expert
#         elif expert["ctc"] >= SM['ctc'] and expert["ctc"] != FM['ctc']:
#              SM=expert
#              print(SM["ctc"])

# fetchmax()
# """
# """
# def sumodtwo(target):
#     for expert1 in experts:
#         for expert2 in experts:
#             if expert1["ctc"]+expert2["ctc"]==target:print(expert1,expert2)

# sumodtwo(10)
# """
# def sumoftwo(target):
#     table = {}
#     for index, expert in enumerate(experts):
#         substract = target - expert["ctc"]
#         if substract in table:
#             return [experts[table[substract]]['role'],experts[index]['role']]
#         table[expert["ctc"]]=index
# print(sumoftwo(10))
# print(sumoftwo(15))
# print(sumoftwo(70))

# """
# #kadane's algorithm
# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# def findmaxarray():
#     presum = nums[0]
#     maxsum = nums[0]

# """
# """
# nums = [2, 1, 0, 4, 0, 2, 0, -5, 4]
# def pushzerotolast():
#     i=0
#     for j in range(1,len(nums)):
#         if(nums[i]!=0):
#             i+=1
#         nums[i],nums[j]=nums[j],nums[i]
#         print(nums)
# pushzerotolast()
# print(nums)
# """

# nums=[8,1,2,3,7,8,4,2]
# def pivotal():
#     ps=0
#     v=nums[0]
#     ts = sum(nums)
#     for v in nums:
#         if ps == ts - ps - v:
#             return v
#         else:
#             ps+=v
#             v+=1
# result = pivotal()
# print(result)
# """
# def insertNewSlot(old,new):
#     size = len(old)
#     updated = []
#     index = 0

#     #add any non overlapping intervals before merging
#     while index < size and old[index][1] < new:
#         updated.append(old[index])
#         index+=1

#     #merging 
#     while index < size and old[index][0] <= new:
#         new[0] = min(old[index][0],new[0])
#         new[1] = min(old[index][1],new[1])
#         index+=1

#     while index < size:
#         updated.append(old[index])
#         index+=1
# insertNewSlot([[1,3],[6,9]],[2,5])
# """
# #Dutch Sorting algo

# def dutchsort(arr):
#     left = index = 0
#     right = len(arr) - 1
#     while index <= right:
#         if arr[index] == 0:
#             arr[left],arr[index] = arr[index], arr[left]
#             index+=1
#             left+=1

#         elif arr[index] == 0:
#             index+=1
#         else:
#             arr[right],arr[index] = arr[index], arr[right]
#             right-=1
#     print(arr)
# dutchsort([2,0,0,1,0,2,0,1])

def dispense(denomination,ammount):
    poss=[ammount+1]*(ammount+1)
    poss[0]=0
    for denom in denomination:
        for index in range(denom,len(poss)):
            poss[index]=min(poss[index],poss[index-denom]+1)
    return poss[ammount] if poss[ammount] <= ammount+1 else -1

print(dispense([100,500,200],2000)) 