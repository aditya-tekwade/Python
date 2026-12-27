import time
import multiprocessing

def SumCube(No):
    sum = 0
    for i in range(1,No + 1,1):
        sum = sum + i ** 3
    return sum


def main():
    Start_Time = time.perf_counter()
    Data = [10000000,20000000,30000000,40000000]
    Result = []

    Pobj = multiprocessing.Pool()
    Result = Pobj.map(SumCube,Data)
    Pobj.close()
    Pobj.join()

    print(Result)
    End_Time = time.perf_counter()

    print("time Requried :", End_Time - Start_Time)

if __name__ == "__main__":
    main()