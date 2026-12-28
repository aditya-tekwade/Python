def main():
    No = int(input("Give me Number for print *:- "))
    Display(No)
    
def Display(No):

    for i in range(0,No,1):
        print("* " * No,end="")
        print(" ")
        i = i + 1

if __name__ == "__main__":
    main()