A="infy"
B="infosys"
def subs():
    i=0
    for j in range(len(B)):
        if A[i]==B[j]:
            i+=1
        if(i==len(A)):
            return 1
    return 0
        
print(subs())


#just for matching the character 
# A="ctc"
# B="cognizant technology"
# s = iter(A)
# print(all(each in s for each in B))


