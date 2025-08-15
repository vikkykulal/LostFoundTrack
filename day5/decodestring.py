def decode(digits):
    dynamic=[0]*(len(digits)+1)
    dynamic[0]=1
    dynamic[1] = 1 if digits[0]!="0" else 0
    for num in range(2,len(digits)+1):
        if digits[num-1]!="0":
            dynamic[num]+=dynamic[num-1]
        if 1<=int(digits[num-2:num]) <= 26:
            dynamic[num]+=dynamic[num-2]
    return dynamic[len(digits)]

print(decode("2212"))
print(decode("206"))
print(decode("220"))