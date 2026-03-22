def calculator():
    print("\n-----basic calculater----")
    print("1.add")
    print("2.subtract")
    print("3.multiply")
    print("4.divide")
    print("5.exit")
    while True:
        choice=input("\nenter choice(1-5)")
        if choice=='5':
            print("exiting....")
            break
        if choice not in ['1','2','3','4']:
            print("invalid choice! try again")
            continue
        try:
            num1=float(input("enter first number:"))
            num2=float(input("enter secound number"))
        except:
            print("invalid input! enter numbers only")
            continue
        if choice=='1':
            print("result=",num1+num2)
        elif choice=='2':
            print("result=",num1-num2)
        elif choice=='3':
            print("result=",num1*num2)
        elif choice=='4':
            if num2==0:
                print("error! division by zero")
            else: 
                print("result=",num1/num2)
calculator()