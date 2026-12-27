import threading

def demo():
    print("Inside Demo",threading.get_ident())

def Hello():
    print("Inside Hello",threading.get_ident())

def main():
    print("Inside Main",threading.get_ident())

    t1 = threading.Thread(target=demo)
    t2 = threading.Thread(target=Hello)
    
    t2.start()
    t1.start()



if __name__ == "__main__":
    main()
