def main():
    Data = []
    Size = int(input("Number of Elements: "))
    print("Please enter the elements : ")
    for i in range(Size) :
        No = int(input())
        Data.append(No)
    print("User Entered data : ",Data)

if __name__ == "__main__":
    main()