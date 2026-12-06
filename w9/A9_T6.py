########################################################
# Task A9_T6
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
lines=[]
def ask():
  print("Options:\n1 - Insert line\n2 - Save lines\n0 - Exit")
  try:
    choice=int(input("Your choice:"))
    if choice==1:
        text=input("Insert text:")
        lines.append(text+"\n")
    elif choice==2:  
      filename=input("Insert filename:")
      with open(filename,"w") as f:
        f.writelines(lines)
  except ValueError:
    print("insert a number")
      
  return choice    
def main():
  print("Program starting.")
  try:
    choice=ask()
    while choice !=0:
      choice=ask()
  except KeyboardInterrupt:
    if len(lines) > 0:
      yesorno=input("Save before quit(y/n)?:")
      if yesorno=="y" or yesorno=="Y":
        filename=input("Insert filename:")
        with open(filename,"w") as f:
          f.writelines(lines)     
  print("Program ending.")
main()  