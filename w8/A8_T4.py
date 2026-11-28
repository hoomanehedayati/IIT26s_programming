import timee
def option():
  print("Options:\n1 - Calculate amount of timestamps during year\n2 - Calculate amount of timestamps during month\n3 - Calculate amount of timestamps during weekday\n0 - Exit")
def askchoice():
  choice=int(input("Your choice:"))  
  return choice
def main():
  print("Program starting.")
  file=input("Insert filename:")
  option()
  choice=askchoice()
  timee.read(file)
  while choice!=0:
    if choice==1:
      timee.year(file)
    elif choice==2:
      timee.month(file)
    elif choice==3:
      timee.week(file)
    option()
  else:
    print("invalid choice")
    choice=askchoice()  
  print("Exiting program.\n")      
  print("Program ending.")
main()  