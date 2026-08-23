emp_name=input("Enter the employee name: ").strip().capitalize()
performance=input("Enter the performance rating (Excellent/Good/Fair): ").strip().capitalize()
job_type=input("Enter the job type (FT/PT): ").strip().capitalize()
experment_year=int(input("Enter the years of the experience: "))
if experment_year< 1:
    print("no experience commission")
elif  1<=experment_year<=5:
    if performance=="Excellent":
      if job_type=="FT": 
        print("The experience commission is 10%")
      elif job_type=="PT":
        print("The experience commission is 5%")
    elif performance=="Good":
       print("The experience commission is 3%")
    elif performance=="Fair":
         print("no experience commission")
    else:
           print("Invalid input for performance rating")     
elif experment_year>5:
    if performance=="Excellent":
       if job_type=="FT": 
        print("The experience commission is 20%")
       elif job_type=="PT":
        print("The experience commission is 10%")
    elif performance=="Good":
       print("The experience commission is 7%")
    elif performance=="Fair":
         print("The experience commission is 2%")
    else:
         print("Invalid input for performance rating")
else:
     print("Invalid input for years of experience")