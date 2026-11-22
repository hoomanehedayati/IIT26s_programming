def insert():
  nums=input("Insert comma separated integers:")
  nums=nums.split(",")
  return nums
def correct(nums):
    newnums = []
    for i in nums:
        if i.isdigit():
            newnums.append(i)
        else:
            print(f"Invalid value '{i}' detected.")
    return newnums  
def howmany(nums):
  total=0
  for i in nums:
    total+=int(i)
  return total
def isoddd(number):
  if number % 2 == 0:
    return "even"
  else:
    return "odd"

def main():
  print("Program starting.")
  nums=insert()
  newnums=correct(nums)
  if len(newnums)>0:
    print(f"There are {len(newnums)} integers in the list.")
    quantity=howmany(newnums)
    isodd=isoddd(quantity)
    print(f"Sum of the integers is {quantity} and it's {isodd}")
  else:  print("No values to analyse.")
  print("Program ending.")
main()  