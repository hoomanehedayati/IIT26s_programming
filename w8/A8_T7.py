from svgwrite import Drawing, cm
import svgwrite
from svgwrite.shapes import Rect, Circle, Polygon
def option():
  print("Options:\n1 - Draw square\n2 - Draw circle\n3 - Draw hexagon\n4 - Save svg\n0 - Exit")
def askchoice():
  choice=int(input("Your choice:"))  
  return choice
def square(draw):
  print("Insert square")
  x=float(input("- Left edge position:"))
  y=float(input("- Top edge position:"))
  length=float(input("- Side length:"))
  color=input("- Fill color:")
  scolor=input("- Stroke color:")
  draw.add(Rect(insert=(x,y),size=(length,length),fill=color, stroke=scolor))
def circle(draw):
  print("Insert circle")
  x=int(input("- Center X coord:"))
  y=float(input("- Center Y coord:"))
  radius=float(input("- Radius:"))
  color=input("- Fill color:")
  scolor=input("- Stroke color:")  
  draw.add(Circle(center=(x,y), r=radius, fill=color,stroke=scolor))
def hexagon(draw):
  print("Insert hexagon details:")
  x=int(input("Middle point X:"))  
  y=int(input("Middle point Y:"))
  length=int(input("Apothem length:"))
  fill=input("Insert fill:")
  stroke=input("Insert stroke:")
  points=[
    (x-length,y),
    (x-length/2,y-length*0.866),
    (x+length/2,y-length*0.866),
    (x+length,y),
    (x+length/2,y+length*0.866),
    (x-length/2,y+length*0.866)
  ]
  draw.add(Polygon(points=points,fill=fill,stroke=stroke))
def save(draw):
  file=input("Insert file name:")  
  print(f"Saving file to '{file}'")
  yesorno=input("Proceed (y/n)?:")
  if yesorno=="y":
    draw.filename = file
    draw.save(pretty=True, indent=2)
    print("Vector saved successfully!")
  else:
    print("Saving cancelled.")  

def main():
  dwg=svgwrite.Drawing()
  print("Program starting.")
  option()
  choice=askchoice()
  while choice!=0:
    if choice==1:
      square(dwg)
    elif choice==2:
      circle(dwg)
    elif choice==3:
      hexagon(dwg)
    elif choice==4:
      save(dwg)  
    option()
    choice=askchoice()  
  print("Exiting program.\n")
  print("Program ending.")       
if __name__ == "__main__":
    main()  