def convert(word1,word2):
    rowSize=len(word1)+1
    colSize=len(word2)+1
    grid = [[0]* colSize for _ in range(rowSize)]
    #initialize 0th column of all row
    for row in range(rowSize):grid[row][0] = row
    #initialize all columns in 0th row
    for col in range(colSize):grid[0][col] = col
    #fin min or copy diagnal
    for row in range(1,rowSize):
        for col in range(1,colSize):
            #copy diagnal if both are same
            if word1[row-1] == word2[col-1]:
                grid[row][col] = grid[row-1][col-1]
            else:
                grid[row][col] = 1+(min(grid[row-1][col-1],min(grid[row-1][col],grid[row][col-1])))
    return grid[-1][-1]
print(convert("horse","rose"))
print(convert("get","got"))
print(convert("help","elph"))
print(convert("horse","ros"))
print(convert("hello","ollo"))