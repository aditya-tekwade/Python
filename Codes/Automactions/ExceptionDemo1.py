def main():
    print("Enter First No:- ")
    No1 = int(input())

    print("Enter Second No:- ")
    No2 = int(input())

    try:
        Ans = No1 / No2
    except Exception as e:
        print(f"Error: {e}")
        return
    print("Division is:,",Ans)

if __name__ == "__main__":
    main()
