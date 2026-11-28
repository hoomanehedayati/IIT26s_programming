
import analyse
def askchoice():
  choice=int(input("Your choice:"))
  return choice
def options():
  print("1 - Read values\n2 - Amount of values\n3 - Calculate sum of values\n4 - Calculate average of values\n0 - Exit")

def main():
  print("Program starting.")
  listread=[]
  options()
  choice=askchoice()
  while choice != 0:
    if choice==1:
      listread=analyse.read()
    elif choice==2:
      result=analyse.amountvalue(listread)
      print(result)
    elif choice==3:
      result=analyse.summ(listread)
      print(result)
    elif choice==4:
      result=analyse.avg(listread)
      print(result)
    options()
    choice=askchoice()
  print("Exiting program.")
  print("Program ending.")

main()
