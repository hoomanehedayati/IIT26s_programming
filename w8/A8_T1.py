from time import sleep
def options():
  print("Options:\n1 - Set pause duration\n2 - Activate pause\n0 - Exit")
  choice=int(input("Your choice:"))
  return choice
def program(choice):  
  pause = None
  while choice != 0:
    if choice == 1:
      pause=float(input("Insert pause duration (s):"))
      choice=options()
    elif choice==2 and  pause is None:
      print("Pause is not set.\nSet pause first.")
      choice=options()
    elif choice ==2 and pause != "":
      print(f"pausing for {pause} seconds")
      sleep(pause)
      choice=options()
  print("Exiting program.")  

def main():
  print("Program starting.")
  option=options()
  task=program(option)
  print("Program ending.")
main()  