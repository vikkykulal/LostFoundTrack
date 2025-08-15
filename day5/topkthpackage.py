def findPivot(myPackages,start,end):
    pivotData = myPackages[end]
    init = start-1
    #traversal
    for current in range(start,end):
        if myPackages[current]<=pivotData:
            init+=1
            myPackages[init],myPackages[current]=myPackages[current],myPackages[init]
    #always perform swap b/w init+1 and end
    myPackages[end],myPackages[init+1]=myPackages[init+1],myPackages[end]
    return init+1
def quickSelect(myPackage,top,start,end):
    if start==end: return myPackage
    pivotalpoint=findPivot(myPackage,start,end)
    