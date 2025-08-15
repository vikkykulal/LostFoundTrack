nums = [131,11,48]
def distinct():
    # whole_string = ""
    # for each in nums:whole_string+=str(each)
    # print(sorted(set(whole_string)))
    bool_arr = [False]*10
    for each in  nums:
        while each>0:
            bool_arr[int(each%10)]=True
            each//=10
    for index,each in enumerate(bool_arr):
        if each==True:print(index,end=" ")
    print()
distinct()