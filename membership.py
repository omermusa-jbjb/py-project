admins=["Ahmed", "Ali", "Mohamed", "Reem", "Sara", "Omar", "Khaled", "Yasser", "Amr", "Hossam"]
name= input("Enter your name: ").strip().capitalize()

if name in admins:

    print(f"you are an admin, welcome {name}!")
    option= input("Do you want to update or delete your info? ").strip().capitalize()
    if option == "Update":
         new_name= input("enter your new name:").strip().capitalize()
         admins[admins.index(name)]= new_name
         print(f"your name has been updated to {new_name}.")
         print(admins)
    elif option == "Delete":
            admins.remove(name)
            print(f"your name has been deleted from the admin list.")
            print(admins)


else:   
     
     status= input("you are not an admin, add you? y,n?").strip().capitalize()
     if status=="y":
      print("you have been added to the admin list.")
      admins.append(name)
      print(admins)
     else:
      print("you are not an admin.")