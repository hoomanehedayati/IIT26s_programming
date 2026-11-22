def collect():
  numberlist=[]
  print("Collect positive integers.")
  number=int(input("Insert positive integer(negative stops):"))
  numberlist.append(number)
  while number > 0:
    number=int(input("Insert positive integer(negative stops):"))
    numberlist.append(number)
  return numberlist
def display(numberlist):
  print(f"Displaying {len(numberlist)-1} integers:")
  for i in range(len(numberlist)-1):
    print(f"- Index {i} => Ordinal {i+1} => Integer {numberlist[i]}")
def main():
  print("Program starting.")
  nums=collect()
  display(nums)
  print("Program ending.")
main()  