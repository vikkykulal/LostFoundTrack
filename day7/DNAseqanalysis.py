def DNASequence(sample,dna):
    rowSize=len(sample)+1
    colSize=len(dna)+1
    grid = [[0]* colSize for _ in range(rowSize)]
    
    for row in range(1,rowSize):
        for col in range(1,colSize):
            #copy diagnal and +1 if both are same
            if sample[row-1] == dna[col-1]:
                grid[row][col] = grid[row-1][col-1] + 1
            else:
                grid[row][col] = max(grid[row-1][col],grid[row][col-1])
    return grid[-1][-1]
print(DNASequence("abcde","ace"))
print(DNASequence("abc","def"))
print(DNASequence("aggtab","gxtxayb"))
print(DNASequence("aaaa","aa"))