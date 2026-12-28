def main():
    No = int(input("Give No for Factorial:- "))
    Display(No)
    
def Display(No):
    i = 1
    fact = 1
    for i in range(i,No + 1 ,1):
        fact = fact * i
        i = i + 1
    
    return print(f"factorial of {No} is {fact}")

if __name__ == "__main__":
    main()