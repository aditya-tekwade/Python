from functools import reduce

def checkeven(No):
    return(No % 2 ==0)

def Increment(No2):
    return No2 + 1 

def Addtion(No,No2):
    return No + No2 

def main():
    Data = [1,2,3,4,5,6]

    print("Input data",Data)

    Fdata = list(filter(checkeven , Data))
    Mdata = list(map(Increment,Fdata))
    Rdata = list(reduce(Addtion,Mdata))


    print("Data After Filter:-", Fdata)
    print("Data After Map:-", Mdata)
    print("Data After Reduse:-", Rdata)

if __name__ == "__main__":
    main()