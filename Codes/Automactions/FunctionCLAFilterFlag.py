import sys

def main():
    if(len(sys.argv) == 1):
        print("not able to provide command line arguments")
        print("Use --h for getting help")
        print("Use --u for getting the usage of the program")
        return

    if(len(sys.argv) != 3):
        print("Please provide two numbers as command line arguments.")
        return
    
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])
    Ans = No1 / No2

    print("Division is:-",Ans)

if __name__ == "__main__":
    main()
