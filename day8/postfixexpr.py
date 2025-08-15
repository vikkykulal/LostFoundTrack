def postfixeval(expr):
    stack = []
    for num in expr:
        if num in "+-*/":
            opnd1=stack.pop()
            opnd2=stack.pop()
            if num=='+':stack.append(opnd2+opnd1)
            elif num=='-':stack.append(opnd2-opnd1)
            elif num=='*':stack.append(opnd2*opnd1)
            else:
                if opnd1>0:stack.append(opnd2//opnd1)
                else:stack.append(0)
        else:stack.append(int(num))
    return stack[0]
print(postfixeval(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))
print(postfixeval(["2","3","*","3","+"]))