########################################################
# Task A10_T1
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
lines=[]
def main():
  print("Program starting.")
  file=input("Insert filename:")
  filehandler=open(file)
  for line in filehandler:
    line=line.strip()
    if line != "":
      lines.append(line)
  print("# --- Vertically --- #")
  for i in lines:
      print(i)     
  print("# --- Vertically --- #")
  print("# --- Horizontally --- #")
  for i in lines:
     print(i,end=", " if i !=lines[-1] else "\n")
  print("# --- Horizontally --- #")   
  print("Program ending.")
main()