arr = [14,23,7,15,20]
def quick(arr):
    if len(arr)<=1:
        return arr
    p=arr[len(arr)//2]
    l=[x for x in arr if x<p]
    m=[x for x in arr if x==p]
    r=[x for x in arr if x>p]
    return quick(l)+m+quick(r)

print(quick(arr))