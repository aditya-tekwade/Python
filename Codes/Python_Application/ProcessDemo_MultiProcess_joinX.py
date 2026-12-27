import multiprocessing
import os
def SumEven():
    print("SumEven process is Started with Pid",os.getpid())
    print("SumEven process is Started with PPid",os.getppid())


def SumOdd():
    print("SumOdd process is Started with Pid",os.getpid())
    print("SumOdd process is Started with PPid",os.getppid())



def main():
    print("Main Process is started with PID : ",os.getpid())
    print("Prarent Process of main process PPID: ",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)
    
    t1.start()
    t2.start()
 
    t1.join()
    t2.join()


    print("Main Process is Ended")

if __name__ == "__main__":
    main()