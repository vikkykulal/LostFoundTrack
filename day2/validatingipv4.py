ip="222.111.111.222"
def validateip():
    l=1
    a=0
    dot=0
    for i in range(len(ip)):
        if ip[i]!='.':
            a=a*10+int(ip[i])
            dot=0
        if ip[i]=='.':
            a=0
            dot+=1
            l+=1
        if a>255 or dot>1 or l>4:
            return False
    return True
print(validateip())

# a=ip.split(".")
# print(a)
# if(len(a)>4):
#     print(False)
