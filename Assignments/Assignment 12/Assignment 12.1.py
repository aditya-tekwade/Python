def main():
    Name = input("Give One Name:- ")

    Result = Demo(Name)

    if Result == True:
        print("Vowel")
    else:
        print("Not Vowel")


def Demo(Name):

    for i in Name:
        if((i =='E' ) or (i == "A") or  (i == 'I') or (i == 'O') or (i == 'u') == True):
            return True
        else :   
            pass
            
    return False

if __name__ == "__main__":
    main()



#Output
# Give One Name:- Aditya
# Vowel
