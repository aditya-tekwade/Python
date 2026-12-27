def Addition(No1,No2):
    Result = 0 
    Result = No1 + No2
    return Result

def main():
    value1 = int(input("Enter 1st no: "))
    value2 = int(input("Enter 2nd no: "))

    sum = Addition(value1,value2)
    
    print("Addtion is:", sum)

if(__name__ == "__main__"):
    main()

