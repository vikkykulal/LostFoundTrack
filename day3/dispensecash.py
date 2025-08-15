def coinChange(denomination,required,count):
    if not denomination or required<=0:
        return -1 if required>0 else count
    else:
        currentDenom=denomination[0]
        if required>=currentDenom:
            required-=currentDenom
            count+=1
            return coinChange(denomination,required,count)
        else: return coinChange(denomination[1:],required,count)
av=[100,500,200]
av.sort()
print(coinChange(av[::-1],8700,0))
print(coinChange(av[::-1],700,0))
print(coinChange(av[::-1],10000,0))
    

