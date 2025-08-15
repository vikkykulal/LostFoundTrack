def dispense(denominations,requireed):
    poss=[requireed+1]*(requireed+1)
    poss[0]=0
    for currency in denominations:
        for index in range(currency,len(poss)):
            poss[index]=min(poss[index],poss[index-requireed]+1)
    return poss[requireed] if poss[requireed]<=requireed else -1


print(dispense([500,200,100],700))