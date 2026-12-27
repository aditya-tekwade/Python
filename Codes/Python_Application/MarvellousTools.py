checkeven  = lambda No : No % 2 == 0

Increment = lambda No2: No2 + 1

Addtion = lambda A,B : A + B

def filterX(Task,Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            Result.append(no)
    return Result

def MapX(Task,Elements):
    Result = list()

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

def reduceX(Task,Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no + 1)

    return Ret