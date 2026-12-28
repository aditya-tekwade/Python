def main():
    Display()
    
def Display():
    Count = 0
    i = 1
    for i in range(0,1000,1):
        if(i % 2 == 0):
            print(i,end=" ")
            Count = Count + 1
        if(Count > 10):
            break 
    i = i + 1

if __name__ == "__main__":
    main()