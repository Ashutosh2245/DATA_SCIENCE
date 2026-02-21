#LAMBDA FUNCTION..

y = lambda a,b:a+b
print(y(3,4))

y=lambda x:x**3
print(y(4))

y= lambda a,b,c:a*b*c
print(y(2,3,5))

y= lambda n : n+3 if n>3 else n+1
print(y(3))

#WAP to find that given no. is even or odd.
n=int(input("Enter the no."))
def f(n):
    if n%2==0:
        return 'Even'

    else:
        return 'odd'
y=f(n)
print(y)

#USING LAMBDA FUNCTION.
y=lambda n: 'Even' if (n%2==0) else 'odd'
n=int(input("Enter the no:"))
print(y(n))

#Change the program into LAMBDA function.
n=int(input())
def func1(n):
    if n>5:
        return 5+n
    elif n>=10:
        return 10+n
    else:
        return 0
y=func1(n)
print(y)


# USING LAMBDA FUNCTION.

y=lambda n : n+5 if n>5 else (n+10 if n>=10 else 0)
n=int(input("Enter the no:"))
print(y(n))


# MAP FUNCTION.
#Square every elements of list using map function.
lst=[1,2,3,4]
def sq(n):
    return n**2
y=list(map(sq,lst))
print(y)

# Add 2 in every element of list.
l=[1,2,3,4,5]
def func1(n):
    return n+2
y=list(map(func1,l))
print(y)

#Print length of strings (elements) of  given list using map  function.
l=['Ram','Sita','Mohan','Rita']
def len_of_str1(str):
    return len(str)
y=list(map(len_of_str1,l))
print(y)


#Using lambda function.
l=['Ram','Sita','Mohan','Rita']
y=list(map(lambda str: len(str),l))
print(y)


#QUESTION.
n=input("Enter the number separated by comma:")
p=n.split(',')
l=list(map(int,p))
print(l)


#Add elements of two lists using map function.
l1=[1,2,3]
l2=[5,7,8]
def add (a,b):
    return a+b
y=list(map(add,l1,l2))
print(y)

#Using lambda function.
l1=[1,2,3]
l2=[5,7,8]
y=list(map(lambda l1,l2:l1+l2))
print(y)


#l=['ram','sita','mohan']
#change into uppercase

