#without DP
# def all_sub_palindrome(string):
#     max_len = 0
#     for k in range(len(string)):
#         #even palindrome
#         i=k-1
#         j=k+1
#         while i>=0 and j<len(string) and string[i]==string[j]:
#             max_len = max(max_len,j-i+1)
#             i-=1
#             j+=1
#     return max_len

# print(all_sub_palindrome("HLHLHHL"))
# print(all_sub_palindrome("HHLLHH"))
# print(all_sub_palindrome("HHHL"))

# #with DP(Dynamic programming)
# def all_sub_palindrome(sample,dna):
#     rowSize=len(sample)+1
#     colSize=len(dna)+1
#     grid = [[0]* colSize for _ in range(rowSize)]
    
#     for row in range(1,rowSize):
#         for col in range(1,colSize):
#             #copy diagnal and +1 if both are same
#             if sample[row-1] == dna[col-1]:
#                 grid[row][col] = grid[row-1][col-1] + 1
#             else:
#                 grid[row][col] = max(grid[row-1][col],grid[row][col-1])
#     return grid[-1][-1]

# pattern = "HLHLHHL"
# print(all_sub_palindrome(pattern,pattern[::-1]))
# pattern = "HHLLHH"
# print(all_sub_palindrome(pattern,pattern[::-1]))
# pattern = "HHHL"
# print(all_sub_palindrome(pattern,pattern[::-1]))


def all_sub_palindrome(pattern):
    size = len(pattern)
    grid = [[0] * size for _ in range(size)]
    #fil length=1 diagnal  as 1
    for i in range(size):grid[i][i]=1
    #fill other diagnals
    for length in range(2,size+1):
        for index in range(size-length+1):
            compare = index+length-1
            if pattern[index] == pattern[compare] and length==2:
                grid[index][compare]=2
            elif pattern[index] == pattern[compare]:
                grid[index][compare]=grid[index+1][compare-1]+2
            else:
                grid[index][compare]=max(grid[index+1][compare],grid[index][compare])
    return grid[0][-1]
print(all_sub_palindrome("HLHLHHL"))
print(all_sub_palindrome("HHLLHH"))
print(all_sub_palindrome("HHHL"))