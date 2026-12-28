def main():
    No = int(input("Give me Number for print *:- "))
    Display(No)
    
def Display(No):

    for i in range(No,0,-1):
        print("* " * i,end="")
        print(" ")

if __name__ == "__main__":
    main()