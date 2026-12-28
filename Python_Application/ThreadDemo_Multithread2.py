import time
import threading

def SumEven(No):
    sum = 0
    print("Sumeventhread started")
    for i in range(2,No,2):
        sum = sum + i

    print("Sum of even elements : ",sum)

def SumOdd(No):
    sum = 0
    print("Sumoddthread started")
    for i in range(1,No,2):
        sum = sum + i

    print("Sum of odd elements : ",sum)

def main():
    print("Main thread started")

    start_time = time.perf_counter()

    t1 = threading.Thread(target=SumEven,args=(900000,))
    t2 = threading.Thread(target=SumOdd,args=(900000,))

    t1.start()
    t2.start()

    end_time = time.perf_counter()

    print(f"Time Required : {end_time - start_time : .4f}")

    print("Main thread terminated")
if __name__ == "__main__":
    main()