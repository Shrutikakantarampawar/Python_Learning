import threading

def Demo() :
    print("Inside Demo : ",threading.get_ident())

def Hello() :
    print("Inside Hello : ",threading.get_ident())

def main():
    print("Inside main : ",threading.get_ident())

    T1 = threading.Thread(target = Demo)
    T2 = threading.Thread(target = Hello)
    
    T1.start()
    T2.start()

if __name__ == "__main__":
    main()