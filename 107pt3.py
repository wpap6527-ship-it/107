row_s = int(input("enter  the number of rows : "))
if row_s%2==0:
    halfdiar = int(row_s/2)

else:
      halfdiar= int(row_s/2)+1
space = halfdiar - 1
for i in range(1 , halfdiar+1):
     for j in range(1 , space + 1):
          print(end = " ")

     space = space - 1
     num = 1
     for j in range(2*i-1):
          print(end= str (num))
          num = num + 1
     print()

space = 1
for i in range(1 , halfdiar):
     for j in range(1 , space + 1):
          print(end = " ")

     space = space + 1
     num = 1
     for j in range(1, 2* (halfdiar - i)):
          print(end= str (num))
          num = num + 1
     print()