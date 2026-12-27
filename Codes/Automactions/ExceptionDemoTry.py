def main():
    try:
        print("Enter First No:- ")
        No1 = int(input())

        print("Enter Second No:- ")
        No2 = int(input())

        Ans = No1 / No2
        print("Division is:,",Ans)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return
    except Exception as e:
        print(f"Error: {e}")
        return
    else:
        print("Division completed successfully.")
    finally:
        print("This block will always execute, regardless of whether an exception occurred or not.")

if __name__ == "__main__":
    main()
