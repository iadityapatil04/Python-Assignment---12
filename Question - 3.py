def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Subtraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1,No2):
   
   if (No2 == 0):
       return "cannot divide by Zero"
   else:
    Result = 0
    Result = No1 / No2
   return Result


def main():
    Value1 = int(input("Enter First number : "))
    Value2 = int(input("Enter Second number: "))

    Ans = Addition(Value1,Value2)
    print("Addition is :",Ans)

    Ans = Subtraction(Value1,Value2)
    print("Subtraction is :",Ans)

    Ans = Multiplication(Value1,Value2)
    print("Multiplication is :",Ans)

    Ans = Division(Value1,Value2)
    print("Division is :",Ans)
    
if __name__ == "__main__":
    main()