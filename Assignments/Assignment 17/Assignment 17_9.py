def main():
    No = int(input("Give me Number:- "))
    Display(No)
    
def Display(No):
    count = 0
    for i in str(No):
        count = count + 1
    print("Count is:-",count)
        

if __name__ == "__main__":
    main()
