#def Area(pi=3.14 ,Radius): #--> Error Default aargument should be at last
def Area(Radius,pi=3.14): 
    result = None
    result = pi * Radius * Radius
    return result

def main():
    ans = Area(10.5)
    print(ans)

    ans = Area(10.5,7.5)
    print(ans)

    ans = Area(pi=7.5,Radius=10.5)
    print(ans)

if(__name__ == "__main__"):
    main()