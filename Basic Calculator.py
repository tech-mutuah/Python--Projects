# Create a calculator
while True:
    num1=float(input("Enter Num1: "))
    op=input("Enter Operator (*/-+)")
    num2=float(input("Enter Num2: "))

    if op =="+":
        print("Results:", num1+num2)
    if op =="-":
        print("Results:", num1-num2)    
    if op == "*":
        print("Results:", num1*num2)
    if op =="/":
        if num2!=0:
            print("Results:", num1/num2)
        else:  
            print("Can't divide by 0") 

    else:
        print("Invalid Operation")

    again=input("Do you want to continue? (yes/no)")
    if again=="yes":
        continue
    if again == "no":
        break            
