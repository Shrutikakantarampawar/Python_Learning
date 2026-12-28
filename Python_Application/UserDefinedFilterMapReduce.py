def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Summation(A,B):
    return A + B



def FilterX(Task,Elements):
    Result = []
    
    for no in Elements:
        Ret = Task(no)
        
        if(Ret == True):
            Result.append(no)

    return Result

def MapX(Task,Elements):
    Result = []
    
    for no in Elements:
        ret = Task(no)
        Result.append(ret)

    return Result

# [3,5,7,9]
def ReduceX(Task,Elements):
    ret = 0
    for no in Elements:
        ret = Task(ret,no)
            
    return ret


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