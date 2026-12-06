########################################################
# Task A10_T2
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
import sys
def sums(values):
  total=0
  for value in values:
    total+=int(value)
  return total
def products(values):
  total=1
  for value in values:
    total*= int(value)
  return total    
def main():
  values=[]
  print("Program starting.")
  file=input("Insert filename:")
  filehandler=open(file,"r")
  for line in filehandler:
    line=line.strip()
    if line!="":
      values.append(line)
  sum=sums(values)    
  product=products(values)
  print(f"# --- Sum of numbers --- #\n{sum}\n# --- Sum of numbers --- #\n# --- Product of numbers --- #\n{product}\n# --- Product of numbers --- #")
  print("Program ending.")
main()  