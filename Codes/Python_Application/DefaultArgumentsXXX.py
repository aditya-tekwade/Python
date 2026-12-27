def Area(Radius=10.5,pi=3.14): 
   result = None
   result = pi * Radius * Radius
   return result

def main():
    ans = Area()
    print(ans)

    ans = Area(20.5)
    print(ans)

    ans = Area(20.5,7.5)
    print(ans)

if(__name__ == "__main__"):
    main()