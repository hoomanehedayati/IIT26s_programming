########################################################
# Task A9_T2
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
import sys

def main():
  print("Program starting.")
  try:
    code=input("Insert exit code(0-255):")  
    code=int(code)
    if code==0:
      print("Clean exit")
      sys.exit(code)
    else:
      print("Error code")  
  except ValueError:
    print("Error code")
main()

    
