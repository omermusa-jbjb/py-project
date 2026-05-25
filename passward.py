tries=4
mainpassword="1234"
inputpassword=input("Enter the password: ")
while inputpassword!=mainpassword:
 tries-=1
 print(f"wrong password, {'last' if tries == 0 else tries} chance left")
 inputpassword=input("Enter the password: ")
 if tries==0:
  print("You have been blocked")
   
  break
else:  print("Welcome")