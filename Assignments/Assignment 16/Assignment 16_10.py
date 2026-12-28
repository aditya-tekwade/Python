def main():
    Name = input("Give me Word:- ")
    Display(Name)
    
def Display(Name):
    i = 0
    count = 0

    while i < len(Name):
        count = count + 1
        i = i + 1

    print(f"Count is :- {count}")
if __name__ == "__main__":
    main()