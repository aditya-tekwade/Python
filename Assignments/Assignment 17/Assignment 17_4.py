def main():
    No = int(input("Give No for Addctions:- "))
    Display(No)
    
def Display(No):
    i = 1
    Result = 1
    for i in range(i,No + 1 ,1):
        Result = Result + i
        i = i + 1
    
    return print(f"Addctions of {No} is {Result}")

if __name__ == "__main__":
    main()