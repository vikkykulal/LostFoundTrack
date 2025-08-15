def stairs(n):
    if n<3:
        return n
    return stairs(n-2)+stairs(n-1)

print(stairs(6))