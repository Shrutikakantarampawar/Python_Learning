def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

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


def main():
    Data = [1,2,3,4,5,6]

    print("print data : ",Data)

    FData = list(FilterX(CheckEven,Data))

    print("Data after filter : ",FData)

    MData = list(MapX(Increment,FData))
    
    print("Data after map : ",MData)
    

if __name__ == "__main__":
    main()