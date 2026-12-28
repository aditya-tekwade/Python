def main():
    No = int(input("Give One Number:- "))
    Display(No)
    
def Display(No):
    i = 2
    for i in range(i,No ,1):
        if 5 % i == 0:
            return print("It is not prime no")
        
    return print("It is prime no")

if __name__ == "__main__":
    main()