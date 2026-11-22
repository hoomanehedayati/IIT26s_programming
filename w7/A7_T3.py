WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday",)
def readfile():
    file=input("Insert filename:")
    filehandler=open(file,"r")
    print(f'Reading file "{file}".')
    rows=[]
    filehandler.readline()
    for line in filehandler:
        line=line.rstrip("\n")
        if line != "":
            rows.append(line)
    filehandler.close()
    return rows        
def analysetimestamps(rows):
    results=[]
    weekdays=[0,0,0,0,0,0,0]
    for i in rows:
        for j in range(len(weekdays)):
            if i.startswith(WEEKDAYS[j]):
                weekdays[j]+=1
    for i in range(len(weekdays)):
        results.append(f"{WEEKDAYS[i]} {weekdays[i]} stamps")
    return results
def displayresults(result):
    print("Displaying results.")
    print("### Timestamp analysis ###")
    for i in result:
        print(f"- {i}")
    print("### Timestamp analysis ###")    
    return None  
def main():
    print("Program starting.")
    file=readfile()
    analyse=analysetimestamps(file)
    display=displayresults(analyse)
    print("Program ending.")
    return None
main()