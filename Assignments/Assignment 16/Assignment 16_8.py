def main():
    No1 = int(input("Give one number :- "))
    Display(No1)
    
def Display(No1):
    for i in range(0,No1,1):
        print("*",end=" ")
if __name__ == "__main__":
    main()