print("Grade checker for Calculus, Leadership and Computing ")
a = float(input("Enter your score for Calculus: "))
b = float(input("Enter your score for Leadership: "))
c = float(input("Enter your score for Computing: "))
if a>= 80:
  print("You have gotten an A")
  print("You have passed the course!")
elif a>= 70:
  print("You have gotten a B")
  print("You have passed the course!")
elif a>= 60:
  print("You have gotten a C")
  print("You have passed the course!")
else:
  print("You have failed the course innit go back to learn common algebra")

if b>= 80:
  print("You have gotten an A")
  print("You have passed the course!")
elif b>= 70:
  print("You have gotten a B")
  print("You have passed the course!")
elif b>= 60:
  print("You have gotten a C")
  print("You have passed the course!")
else:
  print("You have failed the course innit guess you are not becoming a politicial!")

if c>= 80:
  print("You have gotten an A")
  print("You have passed the course!")
elif c>= 70:
  print("You have gotten a B")
  print("You have passed the course!")
elif c>= 60:
  print("You have gotten a C")
  print("You have passed the course!")
else:
  print("You have failed the course go watch Python videos")

sum = a + b + c
avg = float(sum/3)
print("Your overall average for the class is: ", avg)

