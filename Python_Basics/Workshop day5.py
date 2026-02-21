#WAP to create a calculator using conditional statements.
num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))
operation=input("Enter operation(+,-,*,/,**,%,//):")


if operation=="+":
    print(f"Result:{num1+num2}")
elif operation == "-":
    print(f"Result:{num1-num2}")
elif operation == "*":
    print(f"Result:{num1*num2}")
elif operation == "/":
    if num2!=0:
        print(f"Result:{num1/num2}")
    else:
        print("Division by zero is not allowed.")
elif operation == "**":
    print(f"Result:{num1**num2}")
elif operation == "%":
    print(f"Result:{num1%num2}")
elif operation == "//":
    print(f"Result:{num1//num2}")

else:
    print("Invalid operation.")
'''
#WAP to make a program to print the grade of students from obtained marks.

p=int(input("Enter the marks obtained in Physics:"))
c=int(input("Enter the marks obtained in Chemistry:"))
m=int(input("Enter the marks obtained in Mathematics:"))
T=p+c+m
p=(T*100)/300 #p is percentage marks.


if p>=90:
    print("Grade:A+")
elif p>=80:
    print("Grade:A")
elif p>=70:
    print("Grade:B+")
elif p>=60:
    print("Grade:B")
elif p>=50:
    print("Grade:C")
else:
    print("Grade:F")

print("Do Hardwork.")

    

#WAP to make a program to print the division of students from obtained marks.
    
p=int(input("Enter the marks obtained in Physics:"))
c=int(input("Enter the marks obtained in Chemistry:"))
m=int(input("Enter the marks obtained in Mathematics:"))
T=p+c+m
p=(T*100)/300 #p is percentage marks.


if p>=90:
    print("First Division")
elif (p>=80 and p<90):
    print("Second Division.")
elif (p>=70 and p<50):
    print("Third Division")
else:
    print("Fail")

print("Do Hardwork.")

#WAP to check that given point is in which quadrant.

x=int(input("Enter the value of X co-ordinate:"))
y=int(input("Enter the value of Y co-ordinate:"))
if (x>0 and y>0):
    print("Point is in first quadrant.")
elif (x<0 and y>0):
    print("Point is in second quadrant.")
elif (x<0 and y<0):
    print("Point is in third quadrant.")
elif(x==0 and y==0):
    print("Point is origin.")
else:
    print("Point is in fourth quadrant.")

#WAP to check that given word is Palindrome or not.
A=str(input("Enter the string1:"))
B= A[::-1]
if A==B:
    print("Palindrome")
else:
    print("Not Palindrome")

#Loops in python.
#Examples.
for i in range(1,11):
    print("*")


for i in range(1,10):
    print("i")
print("Ashutosh")


for i in range (1,51):
    print(i)

for i in range(1,11):
    print('*')
    print("*" * 5) 

for i in range (1,5):
    print(i*2)


for i in range (1,11):
    print(i*5)

for i in range (1,11):
    print("5*{}={}".format(i,5*i))

for i in range(1,11):
    print(i)
#WAP to print the sum of first 10 natural numbers.
s=0
for i in range (1,11):
    s=s+i
    print(s)

s=0
for i in range (1,11):
    s=s+i #It'll print every intermediate till required sum
print(s)

#Example.
s=0
for i in range (1,6):
    s=s+i
    print("{}*3={}".format(s,s*3))

 #WAP to print the table of any number.   
a=int(input("Enter the val. of number:"))
for i in range(1,11):
       print(i*a)

#Method2.       
a=int(input("Enter the val. of number:"))
for i in range(1,11):
       print("{}*{}={}".format(a,i,a*i))

#WAP to print the factorial of 5.
f=1
for i in range(1,6):
    f=f*i
    #print(f) ---> It'll print evey intermediate value till factorial of 5.
print(f)

#WAP to print the factorial of any given number.
a=int(input("Enter the number:"))
for i in range (1,a+1):
      a=a*i
      #print(a)---> It'll print every intermediate and unwanted step as well.
print(a)

#WAP to print every letter of a word in diiferent lines.
for i in "santosh":
    print(i)

    
#Method2.
a="santosh"
for i in a:
    print(i)

#WAP to print the sum of  ASCII value of letters.
s=input("Enter a string:")
s1=0
for i in s:
    P=ord(i)
    s1=s1+P
print(s1)

#WAP to print the ASCII value of letters.
s=input("Enter a string:")
for i in s:
    P=ord(i)
    print(P)
 
#WAP to find the even numbers between 1 to 2 using looping.

for i in range(1,11):
    if (i%2==0):
        print(i)
    #print(i)---> It's invalid because it is not inside the body of if statement.
#print(i)--->> It'll print only final step.

#WAP to count the letters in any given word.
s=input("Enter the string:")
c=0
for i in s:
    c=c+1
print(c)


#WAP to add the numbers of a list using for loop.
lst=[1,2,3,4]
s=0
for i in lst:
    s=s+i
print(s)

#WAP to print the products of numbers of any given list.
lst=[1,2,3,4,5,6]
s=1
for i in lst:
    s=s*i
print(s)


#WAP to print all the strings from any given list.
lst=[1,'Ram',2,'Sita',3,'Mohan',4,'Rubby']
for i in lst:
    if (type(i)==str):
        print(i)


#WAP to find the total number of strings from any given list.
lst=[1,'Ram',2,'Sita',3,'Mohan',4,'Rubby']
c=0
for i in lst:
    if (type(i)==str):
        c=c+1
print("No. of strings in given list:",c)

#WAP to print the odd numbers from a given list.
lst=[2,5,10,11,16,3,4,1]
for i in lst:
    if (i%2==1):
       print(i)

#WAP to find the no. of odd numbers from a given list.
lst=[2,5,10,11,16,3,4,1]
c=0
for i in lst:
    if (i%2!=1):
        c=c+1
print(c)

#WAP to find and print the strings of length 3 from any given list.
lst=['Ram','Sita','San','Kaka','Mohan']
for i in lst:
    if (len(i)==3):
        print(i)


#WAP to make a new list from the even numbers given in any other list.
lst=[1,2,3,4,5,6,7,8,9,10]
l=[]
for i  in lst :
    if(i%2==0):
       l.append(i)
print(l)

#For print the pattern vertically.
for i in range (1,5):
    print('*')

    
#For print the pattern horizontally.
for i in range (1,5):
    print('*',end='')
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
###WAP to make squares using various methods.

#WAP to make a pattern using 5*5 stars.
for i in range (1,6):
    for j in range (1,6):
        print("*", end='    ' )
    print()
    
#WAP to make a pattern of 12345(5 times)  in vertical lines using nested for loop.
for i in range (1,6):
    for j in range (1,6):
        print(j, end='    ' )
    print()

#WAP to make a pattern of 11111,22222,33333,44444,55555  in vertical lines using nested for loop.
for i in range (1,6):
    for j in range (1,6):
        print(i, end='   ' )
    print()


#WAP to make a pattern of AAAAA,BBBBB,CCCCC,DDDDD,EEEEE in vertical lines using nested for loop.
for i in range (1,6):
    for j in range (1,6):
        print(chr(i+64),end=' ')
    print()

   
#WAP to make a pattern of ABCDE(5 times)  in vertical lines using nested for loop.
for i in range (1,6):
    for j in range (1,6):
        print(chr(j+64),end=' ')
    print()
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#WAP to make triangle.
for i in range(1,5):
    for j in range (1,i+1):
        print('*', end='')
    print()


for i in range(1,5):
    for j in range (1,i+1):
        print('*', end='   ')
    print()


for i in range(1,5):
    for j in range (1,i+1):
        print(j, end='')
    print()

for i in range(1,5):
    for j in range (1,i+1):
        print(i, end='')
    print()


for i in range(1,5):
    for j in range (1,i+1):
        print(chr(i+64), end='')
    print()

    
for i in range(1,5):
    for j in range (1,i+1):
        print(chr(j+64), end='')
    print()

#WAP to make reversed triangle.
for i in range(1,6):
    for j in range (1,6-i+1):
        print('*',end=' ' )
    print()


for i in range(1,6):
    for j in range (1,6-i+1):
        print(i,end=' ' )
    print()


for i in range(1,6):
    for j in range (1,6-i+1):
        print(j,end=' ' )
    print()



for i in range(1,6):
    for j in range (1,6-i+1):
        print(chr(i+64),end=' ' )
    print()


for i in range(1,6):
    for j in range (1,6-i+1):
        print(chr(j+64),end=' ' )
    print()

#Make a triangle from opposite side.
for i in range(1,6):
    for j in range (1,6-i+1):
        print('  ', end = '  ')
    for k in range (1,i+1):
        print('*',end='  ')
    print()
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#WAP to make a pyramid.
#Example-1
for i in range(1,6):
    for j in range (1,6-i+1):
        print('', end = '  ')
    for k in range (1,i+1):
        print('*',end='  ')
    print()


#Example-2
for i in range(1,30):
    for j in range (1,30-i+1):
        print('', end = '  ')
    for k in range (1,i+1):
        print('*',end='  ')
    print()

#Example-3
for i in range(1,11):
    for j in range (1,11-i+1):
        print('', end = '  ')
    for k in range (1,i+1):
        print('*',end='  ')
    print()

#WAP to make a pyradmid in the order of odd elements.
for i in range(1,6):
    for j in range (1,6-i+1):
        print(' ', end = '  ')
    for k in range (1, i):
        print('*',end=' ')
    for p in range(1,i+1):
         print('*', end=' ')
    print()

#Some more examples on for loop.
c=1
for i in range(1,6):
    for j in range (1,i+1):
        print(c,end=' ')
        c=c+1
    print()

c=1
for i in range(1,6):
    for j in range (1,i+1):
        print(chr(c+64),end=' ')
        c=c+1
    print()


c=0
for i in range(1,5):
     for j in range(1,i+1):
         c+=1
         print(chr(c+64),end=" ")
     print()


#while loop.
i=1
while(i<=5):
    print(i+1)
    i=i+1
    print(i)

'''

    
       
     


    





                 
