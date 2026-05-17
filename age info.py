
print("-"*80)
print("you can wright the first or full name of the unit".center(80,"#"))
print("-"*80)


age=int(input('enter your age').strip())
unit=input('please choose time unit : months,weeks,days,hours,minutes,seconds ').strip().lower()

months=int(age *12)
weeks=months*4
days= age *365
hours= days*24
minutes= hours*60
seconds= minutes*60

if unit=="months" or unit=="m":
    print("you choosed the unit months")
    print(f"you lived for:{months}months.")
elif unit=="weeks" or unit=="w":
    print("you choosed the unit weeks")
    print(f"you lived for:{weeks:,}weeks.")
elif unit=="days" or unit=="d":
    print("you choosed the unit days")
    print(f"you lived for:{days:,}days.")
elif unit=="hours" or unit=="h":
    print("you choosed the unit hours")
    print(f"you lived for:{hours:,}hours.")
elif unit=="minutes" or unit=="min":
    print("you choosed the unit minutes")
    print(f"you lived for:{minutes:,}minutes.")
elif unit=="seconds" or unit=="s":
    print("you choosed the unit seconds")
    print(f"you lived for:{seconds:,}seconds.")