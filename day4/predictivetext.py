phone = {
    '2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'
}
result =[]
def finComb(digits,index,current_comb):
    if not digits:return[]
    if index == len(digits):
        result.append(current_comb)
        return
    for letter in phone[digits[index]]:
        finComb(digits,index+1,current_comb+letter)
finComb("234",0,'')
print(result)
# finComb("23",0,'')
# print(result)