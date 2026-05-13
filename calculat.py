#"simple calculate"
num1 = float(input("enter first number: "))
op = input("enter operation (+,-,*,/): ")
num2 = float(input("enter second number: "))
if op =="+":
 print ("result: ", num1 + num2)
elif op=="-":
 print("result: ", num1-num2)
elif op=="*":
 print("result: ",num1*num2)
elif op=="/":
 if num2 !=0:
  print("result: ",num1/num2)
 else:
       print("Error: Division by zero is not allowed.")
else:
  print("Invalid operator. Please use +, -, *, or /.")
