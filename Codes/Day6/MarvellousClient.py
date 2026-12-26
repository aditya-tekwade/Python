from MarvellousTools import *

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