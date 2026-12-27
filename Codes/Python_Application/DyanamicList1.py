

def main():
    Size = int(input("pls Enter range of data:- "))
    data = list()
    sum = 0
    

    for i in range(Size):
        no = int(input("pls give data:- "))
        data.append(no)

    for i in data:
        sum = sum + i         
    
    print("Sum is:- ",sum)

if __name__ == "__main__":
    main()