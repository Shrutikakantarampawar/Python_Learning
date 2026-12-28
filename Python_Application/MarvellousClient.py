from MarvellousTools import *

CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No + 1

Summation = lambda A,B : A + B

def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("print data : ",Data)

    FData = list(FilterX(CheckEven,Data)) # 2,4,6,8

    print("Data after filter : ",FData)

    MData = list(MapX(Increment,FData)) # 3,5,7,9
    
    print("Data after map : ",MData)

    RData = ReduceX(Summation,MData)
        
    print("Data after Reduce : ",RData)
    

if __name__ == "__main__":
    main()