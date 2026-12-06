########################################################
# Task A9_T1
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
def main():
  print("Program starting.\n")
  num=input("Insert a floating-point value (0 to stop):")
  total=0
  while num != "0":
    try:
      total+=float(num)
      count+=1
    except ValueError:
      print(f"Error! '{num}' couldn't be converted to float.".format(num))  
    finally:
      num=input("Insert a floating-point value (0 to stop):")
  print(f"final sum is {total:.2f}".format(total)) 
  print("Program ending")   
main()
