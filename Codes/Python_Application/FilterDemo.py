
def checkeven(No):
    return(No % 2 ==0)

def main():
    Data = [1,2,3,4,5,6]

    print("Input data",Data)


    Fdata = list(filter(checkeven , Data))

    print("Data After Filter:-", Fdata)

if __name__ == "__main__":
    main()