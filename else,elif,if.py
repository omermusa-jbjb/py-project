uname=input("what is your name? ")
ucountry=input("what is your country? ")
jobstatus=input("what is your job status? ")
coursprice=100
if ucountry=="sudan" or ucountry=="syria":
    if jobstatus == "student":
         print(f"hello {uname},becouse you are from {ucountry} and you are a student")
         print(f"the course pprice is {coursprice-70}")
    else:
     print(f"hello {uname},becouse you are from {ucountry}")
     print(f"the course pprice is {coursprice-50}")
elif ucountry=="egypt" or ucountry=="iraq":
    print(f"hello, {uname},becouse you are from {ucountry}")
    print(f"the course pprice is {coursprice-20}")
else:
 
    print(f"hello, {uname},becouse you are from {ucountry}")
    print(f"the course pprice is {coursprice}")