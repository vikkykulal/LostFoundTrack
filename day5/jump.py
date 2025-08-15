def jump(arr):
    i=0
    while(i<len(arr)):
        if arr[i]<=0:return False
        i+=arr[i]
        if i==len(arr)-1:
            return True
    return False


print(jump([2,3,1,1,4]))
print(jump([2,3,2,1,0]))
print(jump([2,3,3,1,4]))
print(jump([2,3,0,1,4]))