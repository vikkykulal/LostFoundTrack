import re
ip=input()
pattern=r'^(\d{1,3}\.){3}\d{1,3}$'
if not re.match(pattern,ip):
    print("false")
    exit(0)
octate=ip.split(".")
for i in octate:
    if len(i)>1 and i==0:
        print("false")
        exit(0)
    if not 0<=int(i)<=255:
        print("false")
        exit(0)
print("true")