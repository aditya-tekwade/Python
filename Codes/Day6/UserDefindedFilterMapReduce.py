def checkeven (No) :
    return No % 2 == 0

def Increment(No2):
    return No2 + 1

def Addtion(A,B) :
    return A + B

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

def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input data",Data)

    Fdata = list(filterX(checkeven , Data))
    Mdata = list(MapX(Increment,Fdata))
    Rdata = reduceX(Addtion,Fdata)



    print("Data After Filter:-", Fdata)
    print("Data After Map:-", Mdata)
    print("Data After Reducs:-", Rdata)

if __name__ == "__main__":
    main()