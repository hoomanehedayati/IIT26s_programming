########################################################
# Task A10_T3
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
def dcrease(values):
  for j in range(len(values)):
    for i in range (len(values)-1):
        if values[i+1]>values[i]:
          temp=values[i]
          values[i]=values[i+1]
          values[i+1]=temp
  return values      
def increase(values):
  for j in range(len(values)):
    for i in range (len(values)-1):
      if values[i]>values[i+1]:
        temp=values[i+1]
        values[i+1]=values[i]
        values[i]=temp
  return values      
def main():
  print("Program starting.")
  file=input("Insert filename:")
  values=[]
  strvalue=""
  filehandler=open(file)
  for line in filehandler:
    line=line.strip()
    if line !="":
      values.append(int(line))
      strvalue+=(line+",")
  filehandler.close()    
  decreased=dcrease(values.copy())    
  increased=increase(values.copy())
  decstr=""
  incstr=""
  for i in decreased:
    decstr+=(str(i)+",")
  for i in increased:
    incstr+=(str(i)+",")
  print(f"Raw '{file}'->{strvalue}")    
  print(f"Ascending '{file}'->{incstr}")
  print(f"Descending '{file}'->{decstr}")
main()  