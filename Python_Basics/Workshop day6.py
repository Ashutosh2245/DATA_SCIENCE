#While loop.
count = 1
while count <= 5:
    print(count)
    count += 1

#WAP to print numbers from 1 to 10 vertically.
i=1
while(i<=10):
    print(i)
    i=i+1
    
#WAP to print numbers from 10 to 1 vertically.
i=10
while(i>=1):
    print(i)
    i=i-1
    
#WAP to find the sum of numbers from 1 to 10.
s=0
i=1
while(i<=10):
    s=s+i
    i=i+1
print(s)
  
#WAP to multiply the numbers from 5 to 1.
i=5
p=1
while(i>=1):
   p=p*i
   i=i-1
   #print(p)-------> It'll print every intermediate and unwanted steps as well.
print(p)

#WAP to print the sum of numbers from 1 to n.
s=0
n=int(input("Enter the number:"))
i=1
while(i<=n):
    s=s+i
    i=i+1
print(s)

#WAP to dispaly the table of any number.
i=1
n=int(input("Enter the number:"))
while(i<=10):
   print(i*n)
   i=i+1

#WAP to find the factorial of any number.

n=int(input("Enter the number:"))
i=n
f=1
while(i>=1):
   f=f*i
   i=i-1
print(f)

# WAProgram to display the Fibonacci sequence up to n-th term.
n=int(input("No. of terms:"))
a=0
b=1
print(a)
print(b)
i=1
while(i<=(n-2)):
    c=a+b
    print(c)
    a=b
    b=c
    i=i+1

    
# WAProgram to display the Fibonacci sequence up to 8th term.

a=0
b=1
print(a)
print(b)
i=1
while(i<=6):
    c=a+b
    print(c)
    a=b
    b=c
    i=i+1

#WAP to find the sum of digits of any given number.

n=int(input("Enter the number:"))
s=0
while(n>0):
   r=n%10
   q=n//10
   s=s+r
   n=q
print(s)

#WAP to find the armstrong number.
n = int(input("Enter a number: "))
l=len(str(n))
s = 0
t= n
while t> 0:
   r= t%10
   s = s+ r**l
   t = t//10
if n == s:
   print(n,"is an Armstrong number.")
else:
   print(n,"is not an Armstrong number.")


#Method2.
n = int(input("Enter a number: "))
l=len(str(n))
s = 0
a= n
while n> 0:
   r= n%10
   q = n//10
   s = s+ r**l
   n=q
if s== a:
   print(a,"is an Armstrong number.")
else:
   print(a,"is not an Armstrong number.")


#WAP to reverse a number.

#Without using while loop.
n = int(input("Enter a no."))
s=str(n)
s1=s[::-1]
n1=int(s1)
print(n1)

#By using while loop.
n= int(input("Enter the no."))
R=0
while(n>0):
    r=n%10
    q=n//10
    R=R*10+r
    n=q
print(R)

#WAP to check that given no. is palindrome or not.
n= int(input("Enter the no."))
R=0
a=n
while(n>0):
    r=n%10
    q=n//10
    R=R*10+r
    n=q
if (R==a):
    print(a,"is a palindrome.")
else:
    print(a,"is not a palindrome")

#WAP to find all armstrong numbers between 1 to 200.
for i in range(1,201):
    l=len(str(i))
    s=0
    a=i
    while(i>0):
         r=i%10
         q=i//10
         s=s+r**l
         i=q
    if(s==a):
        print(s)

#WAP to print sum of all Armstring numbers between 1 to 200.

a=5
if(a>2):
    pass
else:
    print("Hello") #Agar if ke liye statemenent nhi ho to statement ke jagah par pass ka use karte hai,isse error nahi aayegi.


#Break and continue function.

for a in range(1,11):
    print(a)
    if(a==5 or a==7):
        break
    print("Hello")


for a in range(1,11):
    if(a==5 or a==7):
        continue
    print(a)
print("Hello")


##WAP to find the sum of elements of given list.
#Without using looping.
l=[[1,2,3],[4,5,6]]
l1=l[0][0]
l2=l[0][1]
l3=l[0][2]
l4=l[1][0]
l5=l[1][1]
l6=l[1][2]
s=l1+l2+l3+l4+l5+l6
print(s)


#Using looping.
l=[[1,2,3],[4,5,6]]
s=0
for i in l:
    for j in i:
        s=s+j
print(s)

#WAP to check that given  no. is prime or not.
n=int(input("Enter the number:"))
i=2
f=0
while(i<n):
    if(n%i==0):
        f=1
        break
    i=i+1

    
if(f==0):
    print("Given no. is prime.")
else:
    print("Given no. is not prime.")



    
