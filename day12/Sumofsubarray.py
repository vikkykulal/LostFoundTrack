# def subarraySum(myList,window):
#     newList =[]
#     for index in range(0,len(myList),window):
#         cluster = myList[index:(index+window)]
#         newList.append(sum(cluster))
#     return newList
# print(subarraySum([7,3,1,4,2,8,3],3))
# print(subarraySum([7,3,1,4,2,4,5,7,8,3],3))
# print(subarraySum([7,3,1,4,2,8,3,4],3))

# def subarraySum(myList,window):
#     newList =[]
#     for index in range(0,len(myList)):
#         cluster = myList[index:(index+window)]

#         if len(cluster)==window:newList.append(sum(cluster))
#     return newList
# print(subarraySum([7,3,1,4,2,8,3],3))
# print(subarraySum([7,3,1,4,2,4,5,7,8,3],3))
# print(subarraySum([7,3,1,4,2,8,3,4],3))

##complexity n
def subarray(myList,window):
    newList = []
    currentSum = 0
    for each in myList[:window]: currentSum+=each
    newList.append(currentSum)

    for index in range(len(myList)-window):
        currentSum -= myList[index]
        currentSum += myList[index+window]
        newList.append(currentSum)
    return newList
print(subarray([7,3,1,4,2,8,3],3))