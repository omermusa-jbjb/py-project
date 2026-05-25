



myfavwebs=[]
max=5
while max>0:
    web=input("enter your fav website: ")
    myfavwebs.append(f"http://{web.strip().lower()}")
    max-=1

    print(f"websites adde, {max} places left")
    print(myfavwebs)
else:
    print("you have reached the maximum number of websites")

if len(myfavwebs)>0:
    myfavwebs.sort()
    index=0
    print("printing the list of websites") 
    while index<len(myfavwebs):
        print(myfavwebs[index])
        index+=1   