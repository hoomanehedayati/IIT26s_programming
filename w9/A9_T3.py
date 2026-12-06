########################################################
# Task A9_T3
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
def main():
  print("Program starting.")
  try:
    file=input("Insert filename:")
    filehandler=open(file,"r")
    print(f"## {file} ##")
    print("File\nexists")
    print(f"## {file} ##")
  except FileNotFoundError: 
    print(f'Could not read file  {file}.')
  finally:
    print("Program ending.")  
main()  