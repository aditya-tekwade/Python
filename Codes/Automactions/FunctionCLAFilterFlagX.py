import sys

def main():
    if(len(sys.argv) == 1):
        print("not able to provide command line arguments")
        print("Use --h for getting help")
        print("Use --u for getting the usage of the program")
        return
    elif(len(sys.argv) == 2 and sys.argv[1] == "--h" or sys.argv[1] == "--H"):
        print("This script performs division of two numbers provided as command line arguments.")
        print(f"Usage: python {sys.argv[0]} <number1> <number2>")
        return

    elif(len(sys.argv) == 2 and sys.argv[1] == "--u" or sys.argv[1] == "--U"):
        print(f"Usage: python {sys.argv[0]} <number1> <number2>")
        print(f"Example: python {sys.argv[0]} 10 2")
        return



    print("-"*40,"Program Start","-"*40)


    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])
    Ans = No1 / No2

    print("Division is:-",Ans)



    print("-"*40 ,"Program End","-"*40)
if __name__ == "__main__":
    main()
