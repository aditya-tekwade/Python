import Arithamatic

def main():
    value1 = int(input("Enter 1st no: "))
    value2 = int(input("Enter 2nd no: "))

    Result = Arithamatic.Addition(value1,value2)    
    print("Addtion is:", Result)

    Result = Arithamatic.Substraction(value1,value2)
    print("Substraction is:", Result)

    Result = Arithamatic.Multipilcation(value1,value2)
    print("Multipilcation is:", Result)

    Result = Arithamatic.divide(value1,value2)
    print("divide is:", Result)

if(__name__ == "__main__"):
    main()

