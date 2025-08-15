arr3=[]
from twistedprime import isPrime

def primeboundary(start,end):
    if len(start) != len(end):return "invalid"
    else:
        result = [-1]*len(start)
        for index in range(len(start)):
            if start[index]%end[index]!=0:
                diff = end[index]-start[index]
                  
                if isPrime(diff) and diff>=start[index]:
                    result[index] =diff
        return result

print(primeboundary([3, 5, 7],[10, 15, 20]))
print(primeboundary([4, 6, 8],[5, 10, 15]))
print(primeboundary([4, 6, 8],[5, 6, 15]))