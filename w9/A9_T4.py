########################################################
# Task A9_T4
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################
TEMP_MIN = -273.15
TEMP_MAX = 10000
def collectCelcius():
  choice=input("Insert Celsius:")
  try:
    if float(choice) > TEMP_MIN and float(choice) < TEMP_MAX:
      print(f"You inserted {choice} °C")
    else:
      print(f"{choice} temperature out of range.")  
  except ValueError:
    print(f"could not convert string to float: '{choice}'")
  print("Program ending.")  
collectCelcius()  