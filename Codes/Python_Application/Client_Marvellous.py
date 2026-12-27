import MarvellousList 

def main():
    Size = int(input("pls Enter range of data:- "))
    data = takeinput(Size)
    MarvellousList.summaction(data)

def takeinput(Size):
    data = list()
    for i in range(Size):
        print("pls Enter", i + 1," value:- ")
        no = int(input())
        data.append(no)
    
    print("You Enterd this data:- ", data)
    return data


if __name__ == "__main__":
    main()