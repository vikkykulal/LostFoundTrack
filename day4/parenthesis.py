def getALlPAttern(n,pattern=''):
    n_open = pattern.count('(')
    n_close = pattern.count(')')
    if n_close == n:
        return [pattern]
    ans =[]
    if n_open<n:
        ans+=getALlPAttern(n,pattern+"(")
    if n_close<n_open:
        ans+=getALlPAttern(n,pattern+")")
    return ans
print(getALlPAttern(3,' '))