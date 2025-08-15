def validParan(string):
    stack = []
    for paran in string:
        if paran=='(' or paran=='[' or paran=='{':
            stack.append(paran)
        elif paran==')'and stack and stack[-1]=='(':
             stack.pop()
        elif paran==']'and stack and stack[-1]=='[':
            stack.pop()
        elif paran=='}'and stack and stack[-1]=='{':
            stack.pop()
        else: return False
    if not stack:return True

# def validParan(expression):
#     table = {'}':'{',')':'(',']':'['}
#     stack =[]
#     for char in expression:
#         if char in table.values():stack.append(char)
#         elif char in table.keys():
#             if not stack or table[char]!=stack[-1]:
#                 return False
#             stack.pop()
#     return True if not stack else False 


print(validParan("()"))
print(validParan("[)]"))
print(validParan("()[]{}"))
print(validParan("([{}])"))
print(validParan("([)]"))
print(validParan(")[)]"))
