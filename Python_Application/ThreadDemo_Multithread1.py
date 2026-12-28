import time

def SumEven(No):
    sum = 0
    for i in range(2,No,2):
        sum = sum + i

    print("Sum of even elements : ",sum)

def SumOdd(No):
    sum = 0
    for i in range(1,No,2):
        sum = sum + i

    print("Sum of odd elements : ",sum)

def main():
    start_time = time.perf_counter()

    SumEven(900000000)
    SumOdd(900000000)

    end_time = time.perf_counter()

    print(f"Time Required : {end_time - start_time : .4f}")
if __name__ == "__main__":
    main()