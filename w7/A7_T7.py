alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def insert():
  filename=input("Insert config(filename):")
  plugs=input("Insert plugs (y/n)?:")
  print("No extra plugs inserted.")
  rotor1=""
  rotor2=""
  rotor3=""
  reflector=""
  filehandler=open(filename,"r")
  for line in filehandler:
    newline=line.strip().split(":", 1)
    if newline[0]=="Rotor1":
      rotor1 += newline[1]
    if newline[0]=="Rotor2":
      rotor2 += newline[1]
    if newline[0]=="Rotor3":
      rotor3 += newline[1]
    if newline[0]=="Reflector":
      reflector += newline[1]
  filehandler.close() 
  return rotor1, rotor2, rotor3, reflector   
def rotor(char):
  index=alphabet.index(char)
  rotorindex=rotor1[index]
def userinsert():
  newrow=""
  word=input("Insert row (empty stops):")
  while word != "":
    for char in word:
      newchar=rotor(char)
      newrow+=newchar
      




def main():
  file=insert()
  usertext=userinsert()

main()