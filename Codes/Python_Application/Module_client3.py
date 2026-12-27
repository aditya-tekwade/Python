from Arithamatic import Addition,Substraction,Multipilcation,divide

def main():
    value1 = int(input("Enter 1st no: "))
    value2 = int(input("Enter 2nd no: "))

    Result = Addition(value1,value2)    
    print("Addtion is:", Result)

    Result = Substraction(value1,value2)
    print("Substraction is:", Result)

    Result = Multipilcation(value1,value2)
    print("Multipilcation is:", Result)

    Result = divide(value1,value2)
    print("divide is:", Result)

if(__name__ == "__main__"):
    main()

