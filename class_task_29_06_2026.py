# #Sum of even numbers 10 to 20
total=0
for i in range(10,21):
    if i%2==0: 
        total+=i
print(f"sum of even numbers 10 to 20= {total}")
#output
#sum of even numbers 10 to 20= 90

# #Sum of odd numbers 10 to 20 
total=0
for i in range(10,21):
    if i%2==1: 
        total+=i
print(f"sum of od numbers 10 to 20= {total}")

#output
#sum of od numbers 10 to 20= 75

# #Multification of even numbers 10 to 20

total=1
for i in range(10,21):
    if i%2==0: 
        total*=i
print(f"Multification of even numbers 10 to 20 = {total}")

#output
#Multification of even numbers 10 to 20 = 9676800

# #Multification of odd numbers 10 to 20
total=1
for i in range(10,21):
    if i%2==1: 
        total*=i
print(f"Multification of odd numbers 10 to 20 = {total}")

#output
#Multification of odd numbers 10 to 20 = 692835

#perfect Number 
num=int(input("Enter a number : "))
total=0
for i in range(1,num):
    if num%i==0:
        total+=i
if num==total:
    print(f"{num} is Perfect Number")
else:
    print(f"{num} is Not perfect number")

#output
#Enter a number : 28
#28 is Perfect 

#Enter a number : 24
#28 is Not Perfect Number


