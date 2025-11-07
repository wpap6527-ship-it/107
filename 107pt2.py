print("right angle triangle  (*) :")
n = int(input("enter the rows :"))
number = 1
for i in range (n):
   for j in range (1 , i + 1):
       print(number , end = '    ')
       number = number+1
   print()   


 