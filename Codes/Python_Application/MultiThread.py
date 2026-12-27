#This is Serial Processing there is only one thread

def Add(A,B):
     Ans = A+B
     return Ans

def Sub(A,B):
    Ans = A-B
    return Ans

def main():
    print("Main thread Started")

    print("Addition is :",Add(11,10))
    print("Substraction is :",Sub(11,10))
    

    print("Main thread terminated")



if __name__ == "__main__":
    main()