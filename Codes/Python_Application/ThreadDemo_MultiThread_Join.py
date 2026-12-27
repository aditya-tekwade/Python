import time
import threading
# this is only one main thread one Perocess
def SumEven(No):
    Sum = 0
    print("SumEven Thread is Started")

    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)


def SumOdd(No):
    Sum = 0
    print("SumOdd Thread is Started")
    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)


def main():
    print("Main Thread is started")
    start_time = time.perf_counter()

    t1 = threading.Thread(target=SumEven,args=(90000000,))
    t2 = threading.Thread(target=SumOdd,args=(90000000,))
    
    t1.start()
    t2.start()

    
    t1.join()
    t2.join()

    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")
    print("Main Thread is Ended")

if __name__ == "__main__":
    main()