def minPath(grid):
    lenRow = len(grid)
    lenColumn = len(grid[0])
    for row in range(1,lenRow):grid[row][0]+=grid[row-1][0]
    for column in range(1,lenColumn):grid[0][column]+=grid[0][column-1]
    for row in range(1,lenRow):
        for column in  range(1,lenColumn):
            grid[row][column] += min(grid[row][column-1],grid[row-1][column])
    return grid[-1][-1]

print(minPath([[1,3,1],[1,5,1],[4,2,1]]))
print(minPath([[1,2],[1,1]]))
print(minPath([[5]]))

