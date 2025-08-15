def maxtoReachDown(row,col):
#    if row!=col:return 0
    dynamic = [[1]*col for _ in range(row)]
    for nav_row in range(1,row):
        for nav_col in range(1,col):
            dynamic[nav_row][nav_col]=dynamic[nav_row-1][nav_col]+dynamic[nav_row][nav_col-1]
    return dynamic[-1][-1]

print(maxtoReachDown(3,3))
print(maxtoReachDown(1,5))
print(maxtoReachDown(2,2))
print(maxtoReachDown(4,3))
print(maxtoReachDown(5,1))
print(maxtoReachDown(1,1))