def read():
  filename=input("Insert filename:")
  file=open(filename,"r")
  listread=[]
  for line in file:
    if line.strip()!= "":
      listread.append(float(line))
  return listread
def amountvalue(listread):
  length=len(listread)
  print(f"Amount of values {length}")
  return length
def summ(listread):
  total=0
  for i in listread:
    total+=float(i)
  print(f"Amount of values{total}")  
  return total
def avg(listread):
  total=summ(listread)
  amount=amountvalue(listread)
  mean=total/amount
  print(f"Average of values {mean:.2f}")
  return mean