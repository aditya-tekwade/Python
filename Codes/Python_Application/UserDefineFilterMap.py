def checkeven (No) :
    return No % 2 == 0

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

def Increment(No2):
    return No2 + 1

def Addtion(A,B) :
    return A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input data",Data)

    Fdata = list(filterX(checkeven , Data))
    Mdata = list(MapX(Increment,Fdata))


    print("Data After Filter:-", Fdata)
    print("Data After Map:-", Mdata)

if __name__ == "__main__":
    main()