def fact(count):
    if count<=0:return -1
    else:
        dynamic = [0]*(count+1)
        dynamic[0]=1
        for index in range(1,count+1):
            dynamic[index]=index*dynamic[index-1]
    return dynamic[count]
print(fact(5))
print(fact(0))
print(fact(1))