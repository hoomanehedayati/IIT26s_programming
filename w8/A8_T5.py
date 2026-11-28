import login
import os
print("file run:", os.getcwd())
print(open("credentials.txt").read())
def usermenu(user):
  print("User menu:\n1 - View profile\n2 - Change password\n0 - Logout")
  userchoice=int(input("insert your choice"))
  while userchoice != 0:
    if userchoice==1:
      print(f"profile id { user[0]} - {user[1]}")
      userchoice=int(input("insert your choice"))
    print("loggin out...")  

def option():
  print("Options:\n1 - Login\n2 - Register\n0 - Exit")
def askchoice():
  choice=int(input("Your choice:"))
  return choice
def main():
  print("Program starting.")
  option()
  choice=askchoice()
  while choice !=0:
    if choice==1:
      user=login.login()
      if user != None:
        usermenu(user)
    elif choice==2:
      login.register()
    option()
    choice=askchoice()  
  print("Exiting program.\n")
  print("Program ending.")
main()