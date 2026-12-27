import os

def Demo():
    print("Pid is :",os.getpid())
    print("parent  is :",os.getppid()) # parent is CMD when run on cmd


Demo()
