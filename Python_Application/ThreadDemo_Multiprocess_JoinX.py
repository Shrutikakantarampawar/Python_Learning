import multiprocessing
import os

def SumEven():
    print("Sumeven process started with PID : ",os.getpid())
    print("PID of parent process of sumeven is : ",os.getppid())
    

def SumOdd():
    print("Sumodd process started with PID : ",os.getpid())
    print("PID of parent process of sumodd is : ",os.getppid())
        
   

def main():
    print("Main process started with PID : ",os.getpid())
    print("PID of parent process of main process : ",os.getppid())
    print("PID of parent process of main process : ",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

   
    t1.join()
    t2.join()

    print("Main process terminated")
if __name__ == "__main__":
    main()