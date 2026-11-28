from datetime import datetime
MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)
def read(file):
  filehandler=open(file,"r")
  listread=filehandler.readlines()
  filehandler.close()
  return listread
def year(file):
  filee=read(file)
  whichyear=input("Insert year:")
  numberofyear=0
  for line in filee:
    if line.startswith(whichyear):
      numberofyear+=1
  print(f"Amount of timestamps during year '{whichyear}' is {numberofyear}")    
def month(file):
  filee=read(file)
  whichmonth=input("Insert month:")
  indexof=(MONTHS.index(whichmonth))+1
  numberofmonth=0
  for line in filee:
    newlist=list(line)
    if int(newlist[5]+newlist[6]) == indexof:
      numberofmonth+=1
  print(f"Amount of timestamps during month '{whichmonth} is {numberofmonth}'")        
def week(file):
  filee=read(file)
  whichweekday=input("Insert weekday:")
  numberofweek=0
  for line in filee:
    date=datetime.strptime(line.strip(), "%Y-%m-%dT%H:%M")
    if date.strftime("%A") == whichweekday:
      numberofweek+=1
  print(f"Amount of timestamps during weekday '{whichweekday}' is {numberofweek}")