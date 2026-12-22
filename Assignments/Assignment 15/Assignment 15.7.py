def main():
    Data = ["Aditya", "Ram", "Python", "Hello", "Programming"]

    Result = list(filter(lambda Name: len(Name) > 5, Data))

    print("Input Data:- ", Data)
    print("Filtered Strings:- ", Result)

if __name__ == "__main__":
    main()