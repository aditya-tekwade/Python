import sys

def main():
    No1 = sys.argv[1]
    No2 = sys.argv[2]

    Ans = No1 + No2  # it not add it concat because default is string

    print(f"Addition is:- {Ans}")


if __name__ == "__main__":
    main()
