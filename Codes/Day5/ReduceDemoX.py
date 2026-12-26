from functools import reduce

checkeven = lambda No:(No % 2 == 0 )

Increment = lambda No2: (No2 + 1)

Addtion = lambda A,B :(A + B)

def main():
    Data = [1,2,3,4,5,6]

    print("Input data",Data)

    Fdata = list(filter(checkeven , Data))
    Mdata = list(map(Increment,Fdata))
    Rdata = reduce(Addtion,Mdata)


    print("Data After Filter:-", Fdata)
    print("Data After Map:-", Mdata)
    print("Data After Reduse:-", Rdata)

if __name__ == "__main__":
    main()