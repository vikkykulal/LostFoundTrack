import heapq
def mergeAndSort(arr):
    size=len(arr)
    index=0
    ans=[]
    heapq.heapify(arr)
    while(index<size):
        c_min=heapq.heappop(arr)
        ans.append(c_min[0])
        c_min=c_min[1:]
        if c_min!=[]:heapq.heappush(arr,c_min)
        else:index+=1
    return ans

arr=[[1,4,5],[1,3,4],[2,6]]
print(mergeAndSort(arr))