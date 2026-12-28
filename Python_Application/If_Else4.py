age = int(input("Enter your Age : "))

if((age >= 0) and (age <= 10)) :
    print("Ticket price : free")

elif(age >= 11 and age <= 40) :
    print("Ticket price : 1000")

elif(age >= 41 and age <= 65) :
    print("Ticket price : 700")

else :
    print("Ticket price : 500")


