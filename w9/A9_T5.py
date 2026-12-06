########################################################
# Task A9_T5
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
def main():
  red=""
  green=""
  blue=""
  print("Program starting.")
  score=0
  try:
    red=input("Insert red:")
    red=int(red)
    if red < 256 and red>=0:
      score=1
      green=input("Insert green:")
      green=int(green)
      if green < 256 and green>=0:
        score=2
        blue=input("Insert blue:")
        blue=int(blue)
        if blue < 256 and green>=0:
          hex="#{:02X}{:02X}{:02X}".format(red,green,blue)
          print(f"RGB Details:\n- Red {red}\n- Green {green}\n- Blue {blue}\n- Hex {hex}")  
        else:
          print(f'Value "{blue}" is out of the range 0-255.')
      else:
        print(f'Value "{green}" is out of the range 0-255.')
    else:
      print(f'Value "{red}" is out of the range 0-255.')
  except ValueError:
    if score ==0:
      print(f'"{red}" is non-numeric value.')
    elif score ==1:
      print(f'"{green}" is non-numeric value.')  
    elif score==2:
      print(f'"{blue}" is non-numeric value.')  
    print("Couldn't perform the designed task due to the invalid input values.")
  finally:  
    print("Program ending.")
main()