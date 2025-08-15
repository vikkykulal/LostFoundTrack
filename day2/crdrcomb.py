mpass = [900,1200,5600,120,450,670,100,10000,400,120]

def crdrcalc():
    drcount=0
    for amount in range(len(mpass)-1):
        if mpass[amount] > mpass[amount]:
            amount+=1
            drcount+=1
            if drcount>3:
                debit = (drcount-3)*24
                mpass[len(mpass)-1]-=debit
                return mpass
        else:amount+=1
crdrcalc()
print(mpass)


