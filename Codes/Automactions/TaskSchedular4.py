import schedule
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside Task scheduler", datetime.datetime.now())
    schedule.every(5).seconds.do(Display)    

    while True:
        schedule.run_pending()
        time.sleep(1)
        
if __name__ == "__main__":
    main()

