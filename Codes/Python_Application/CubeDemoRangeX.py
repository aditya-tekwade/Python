def SumCube(No):
    sum = 0
    for i in range(1,No + 1,1):
        sum = sum + i ** 3
    return sum


print(SumCube(50000000))
