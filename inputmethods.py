email= "omer-musa@gmail.com"
#print(email[:email.index("@")])
#print(email)
#print(email[:9])
name=input("what\' s your name?").strip().capitalize()
theemail=input("what\' s your email?").strip()

username=email[:email.index("@")]
websit=email[email.index("@")+1:]


print(F"hello {name} your email is {theemail}")
print(f"your username is {username}\n and your website is {websit}")