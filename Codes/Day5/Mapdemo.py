
def checkeven(No):
    return(No % 2 ==0)

def Increment(No):
    return No + 1 

def main():
    Data = [1,2,3,4,5,6]

    print("Input data",Data)

    Fdata = list(filter(checkeven , Data))
    Mdata = list(map(Increment,Fdata))

    print("Data After Filter:-", Fdata)
    print("Data After Map:-", Mdata)
    

if __name__ == "__main__":
    main()