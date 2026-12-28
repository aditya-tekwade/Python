def main():
    No = int(input("Give me Number:- "))
    Display(No)
    
def Display(No):
    Addtion = 0
    for i in str(No):
        Addtion = Addtion + int(i)
    print("Addtion is:-",Addtion)
        

if __name__ == "__main__":
    main()
