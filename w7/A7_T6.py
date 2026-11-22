import random
random.seed(1234)
playerresult=[0,0,0]
compresult=[0,0,0]
def name():
  name=input("Insert player name:")
  print(f"Welcome {name}!")
  print("Your opponent is RPS-3PO.\nGame starts...")
  return name
def menu():
    print("Options:\n1 - Rock\n2 - Paper\n3 - Scissors\n0 - Quit game")
    choice=int(input("Your choice:"))
    print("Rock! Paper! Scissors! Shoot!")
    print()
    return choice
def move(choice):
  if choice==1:
    choice="Rock"
  elif choice==2:
    choice="Paper"
  elif choice == 3:
    choice="Scissors"
  elif choice==0:
    choice="quit"
  return choice  
    
def round(name,move):
  print("#########################") 
  print(f"{name} chose {move}.")     
  print()
  return move
def round2():
   print("#########################") 
   compchoice=random.randint(1,3)
   compchoicestr=move(compchoice)
   print(f"RPS-3PO chose {compchoicestr}.")
   return compchoicestr
def display(user,comp):
  if user=="Rock" and comp=="Scissors":
        print("You win!")
        playerresult[0]+=1
        compresult[1]+=1
  elif user=="Paper" and comp=="Rock":
        print("You win!")
        playerresult[0]+=1
        compresult[1]+=1
  elif user=="Scissors" and comp=="Paper":
        print("You win!")
        playerresult[0]+=1
        compresult[1]+=1
  elif user==comp:
        print("It's a draw!")
        playerresult[2]+=1
        compresult[2]+=1
  else:
        print("RPS-3PO wins!")
        playerresult[1]+=1
        compresult[0]+=1
    
def main():
  print("Program starting.")
  print("Welcome to the rock-paper-scissors game!")
  pname=name()
  choice=menu()
  while choice!=0:
    moveselect=move(choice)
    gameplayer=round(pname,moveselect)
    gamecomp=round2()
    displayy=display(gameplayer,gamecomp)
    choice=menu()
  print("Results:")
  print(f"{pname} - wins {playerresult[0]}, loses {playerresult[1]},draws{playerresult[2]}")
  print(f"RPS-3PO - wins {compresult[0]}, losses {compresult[1]}, draws{compresult[2]}")  
  print("Program ending.")
main()