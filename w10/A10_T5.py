########################################################
# Task A10_T5
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
def factorial(n):
  if n ==0:
    return 1
  else:
    return n*factorial(n-1)
def main():
  print("Program starting.")  
  fac=int(input("Insert factorial:"))
  print(f"factorial {fac}!")
  for i in range(1,fac+1):
    if i != fac:
      print(f"{i}*",end="")
    else:
      print(f"{i}={factorial(fac)}")  
  print("Program ending.")
main()  