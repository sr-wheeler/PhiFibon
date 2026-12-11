import math
voa = input("Input VoA\n>> ")
voa = int(voa)
a = 1
at = 1
b = 1
c = 1
d = b + c
phi = None
while a <= voa and voa < 1475:
  divv = (a / 2)
  flnu = math.floor(divv)
  dif = (divv - flnu)
  if dif == 0:
    c = d + b
    b = d
  elif dif == 0.5:
    d = c + b
    b = c
  at = a + 1
  a = at
if voa <= 1474:
  if dif == 0.5:
    print(d/b)
  elif dif == 0:
    print(c/b)
else:
  print("ERROR:\nVoA must be 1474\nor less!")
