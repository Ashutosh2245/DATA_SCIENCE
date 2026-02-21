###FUNCTION..

'''def func1():
    print("Hello")
#Ye output nahi dega, kyuki yeha function of call nhi kiya gya hai.

func1() #----> Calling of function.
def func1():
    print("Hello")
#It'll give output,kyuki yeha function ko call kiya gya hai.'''



'''def func():
    print("Hello")
    print("Santosh")
func()'''

#Sum of two numbers using functions.
'''def sumofnumbers():
    n1=int(input("Enter the 1st no:"))
    n2=int(input("Enter the 2nd no:"))
    s=n1+n2
    print(s)
sumofnumbers()'''


#Find the area and perimeter of the circle.
'''def f():
     r=float(input("Enter the radius of circle:"))
     a=3.14*(r)**2
     p=2*3.14*r
     print("Area of circle:",a)
     print("Perimeter of circle:",p)
f()'''


#Find simple interest using function.
'''def simpleinterest():
    p=int(input("Enter the amount:"))
    r=int(input("Enter the rate:"))
    t=int(input("Enter the time:"))
    si=(p*r*t)/100
    print("Simple interest:",si)
simpleinterest()'''


#Function using arguments.

'''def funct1(a,b):  #a,b are formal arguments.
    print(a+b)
funct1(3,4) #3 and 4 are actual arguents.'''

#Example of positional argument.
#It is required to give actual argument in the order  in which formal argument is defined.
'''def func1(name,sec):
    print("My name is {}". format(name))
    print("My sec is {}".format(sec))
func1('abc','D')
func1('D','abc')'''

#Keyword argument.
'''def func1(name,sec):
    print("My name is {}".format(name))
    print("My sec is {}".format(sec))
func1(sec='D',name='PQR')'''

#Default argument.
'''def func1(name,sec='F'):
    print("name:",name)
    print("sec:",sec)
#func1('xyz','D') ----->> Isko requirement ke hisab se use krenge, kyuki section ki default value set hai. 
func1('xyz')'''

#Variable length argument.
'''def func(*a):
    s=0
    for i in a:
        s=s+i
    print(s)
func(3,4)
func(3,4,3)
func(1,2,3,4)'''

'''def func(a,b):
    print(a+b)
y=func(3,4)
s=y+5
print(y) # Gives Error.
print(type(y)) #Type--> None Type, y ki is value ko kahi aur use nhi kiya jaa sakta hai.'''

#Application of return.
'''def func(a,b):
    return a+b
y = func(3,4)
s=y+3
print(y)
print(type(y))
print(s)'''

#WAP to print factorial using function.
'''def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
a=int(input("Enter the number:"))
y=fact(a)
print(y)'''


#WAP to print the value of ncr.
'''def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
n=int(input("Enter the value of n:"))
r=int(input("Enter the value of r:"))
y1=fact(n)
y2=fact(r)
y3=fact(n-r)
z=(y1)/(y2*y3)
print(z)'''


#WAP to calculate sum,difference,multiplication and division using return operation.
'''def func1(a,b):
    S=a+b
    Su=a-b
    M=a*b
    D=a/b
    return S,Su,M,D
x,y,z,p=func1(3,4)
print(x)
print(y)
print(z)
print(p)'''


#WAP to make a simple calculator using return operation.
'''a=int(input("Enter the 1st no."))
b=int(input("Enter the 2nd no."))
opr=input("operation +,-,*,/")

def func1(x,y,z):
    if z=='+':
        return x+y
    elif z=='-':
        return x-y
    elif z=='*':
        return x*y
    elif z=='/':
        return x/y
            
      
    else:
        return'invalid operation.'

y=func1(a,b,opr) #Calling of function.

print(y)'''
    
#WAP to print the sum of the factorials from number 1 to 10.    

'''def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
s=0
for j in range (1,11):
    y=fact(j)
    s=s+y
print(s)'''
    

#WAP to print the sum of the factorials from number 1 to n.  
'''def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
s=0
a=int(input("Enter the number:"))
for j in range (1,a+1):
    y=fact(j)
    s=s+y
print(s)'''
    
#WAP to find the prime numbers from 1 to 50 using function.
'''def prime(n):
    f=1
    i=2
  
    while(i<n):
          if(n%i==0):
              f=2
              f=2
              break
          i=i+1
    if(f==1):
      return n
for i in range (1,51):
        y=prime(i)
        print(y)''' #It'll give none in th place of non-prime numbers.
   
   
#Print only prime numbers(excluding None)
'''def prime(n):
    f=1
    i=2
  
    while(i<n):
          if(n%i==0):
              f=2
              f=2
              break
          i=i+1
    if(f==1):
      return n
for i in range (1,51):
    y=prime(i)
    if (y!=None):
        print(y)'''

#Find the armstrong numbers from 1 to 300 using function.
'''def armstr(n):
    s=0
    i=n
    l=len(str(n))
    while(n>0):
         r=n%10
         q=n/10
         s=s+r**l
         n=q
    if (s==n):
        return n
for i in range(1,301):
    n=int(input("Enter the value of n:"))   
    if armstr(str(n)):
       print(n)'''

def arm(n):
    b=len(str(n))
    s=0
    c=n
    while(n>0):
         r=n%10
         q=n//10
         s=s+r**b
         n=q
    if(s==c):
        print(c)
for i in range(1,301):
    y=arm(i)
    if(y!=None):
       print(y)
   
   

# The following code prints armstrong numbers in an interval

# Defining Function
def ArmstrongNumber(n):
  p = len(n)
  n1 = int(n)
  s= 0
  for digit in n:
    s= s+int(digit)**p
  if s == n1:
    return True
  else:
    return False
for n in range(1,301):
  if ArmstrongNumber(str(n)):
    print(n)

    
#WAP to print the alternate prime numbers from 1 to 50.

'''def prime(n):
    f=1
    i=2
  
    while(i<n):
          if(n%i==0):
              f=2
              f=2
              break
          i=i+1
    if(f==1):
      return n
l=[]
for i in range (1,51):
    y=prime(i)
    if (y!=None):
        l.append(y)
print(l[::2])'''

#NESTED FUNCTION.
'''x=10
def funct0():
    x=12
    def functI():
        x=15
        print(x)
    return functI()
funct0()'''

#RECURSION.
'''def fn_fact(n):
    if n==1:
        return 1
    return n*fn_fact(n-1)
a=int(input("Enter the value of a:"))    
y=fn_fact(a)
print(y)'''

#WAP to find the power of any number using recursion.
'''def power(N, P):
    if P == 0:
        return 1
    if P%2 == 0:
      result = power(N, P//2)
      return result * result
    else :
      result = power(N, (P-1)//2)
      return N * result * result  
N=int(input("Enter the value of N:"))
P=int(input("Enter the value of P:"))
print(power(N, P))'''

#Method 2.
'''def power(N, P):
    if P == 0:
        return 1
    return N*power(N,P-1)
y=power(N,P)
N=int(input("Enter the value of N:"))
P=int(input("Enter the value of P:"))
print(y)'''

#WAP to print fibonacci series using recursion upto 8 terms.
'''def fib(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fib(n-1)+fib(n-2)
    
for i in range(1,9):
    y=fib(i)
    print(y)'''

#WAP to print fibonacci series using recursion upto n terms.
'''def fib(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fib(n-1)+fib(n-2)

n=int(input("Enter ther value of n:"))
for i in range(1,n+1):
    y=fib(i)
    print(y) #Prints the series vertically.
    #print(y,end=" ")---------> Prints the series horizontally.'''
    
    


