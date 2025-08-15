arr = [8,10,3,1,4,2,5]
def findMissingInvoice():
    if len(arr)<1:return -1
    else:
        minimum = min(arr)
        while True:
            newTemp = minimum+1
            if newTemp in arr:
                minimum = newTemp
            else:return newTemp
        
ans = findMissingInvoice()
print(ans)