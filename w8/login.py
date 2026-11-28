
import hashlib
def register():
  username=input("Insert username:")
  password=input("Insert password:")
  password_hash=hashlib.md5(password.encode()).hexdigest()
  file=open("credentials.txt","a")
  file.write(f"{username};{password_hash}\n")
  print("File written!")
  file.close()
  print("User registration completed!")
def login():
  username=input("Insert username:")
  password=input("Insert password:")
  password_hash=hashlib.md5(password.encode()).hexdigest()
  file=open("credentials.txt","r")
  for line in file:
    user=line.strip().split(";")
    if username==user[0]:
      if password_hash==user[1]:
        print("Authentication successful!")
        file.close()
        return user
      else:
        print("Authentication failed!")
        file.close()
        return None
  file.close()
  print("Authentication failed!")
