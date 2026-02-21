#FILTER FUNCTION.

#WAP to find the even numbers from a list using filtering.

'''l=[1,2,3,4,16,18,17]
def even(n):
    if(n%2==0):
        return True
l=[1,2,3,4,16,18,17]
y=list(filter(even,l))
print(y)'''

#Using lambda function.
'''l=[1,2,3,4,16,18,17]
y=list(filter(lambda n: True if n%2==0 else False,l))
print(y)'''


#WAP to print the strings (whose length is greater than 3) from alist using filtering.
'''l=['Rita','Sita','Mohan','Vinod']
def len_of_str(st):
    if len(st)>3:
        return True
y=list(filter(len_of_str,l))
print(y)'''


#WAP to print the strings from a list using filtering.
'''l=[1,2,'san','tan','s','Ram']
def func(n):
    if(type(n)==str):
        return True
y=list(filter(func,l))
print(y)'''


###WAP to find the even no. from a given list and make a list using square of even numbers.
'''l=[1,2,3,4,16,18,17]
def even(n):
    if(n%2==0):
        return True
l=[1,2,3,4,16,18,17]
y=list(filter(even,l))
print(y)
lst=y

def sq(n):
    return n**2
z=list(map(sq,lst))
print(z)'''

#Using lambda function.
'''l=[1,2,3,4,16,18,17]
y=list(filter(lambda n: True if (n%2==0) else False ,l))
print(z)'''


#METHODS OF FORMING A LIST.
'''#1.Normal method
l=[1,2,3,4,5]
print(l)

#2.Append method.
l1=[]
for i in range (1,6):
    l1.append(i)
print(l1)

#3.List comprehension.
l2=[i for i in range(1,6)]
print(l2)'''

#WAP to make a list of even numbers from 1 to 10.
'''#Method 1.
l=[2,4,6,8,10]
print(l)

#Method2.
l1=[]
for i in range(1,11):
    if i%2==0:
        l1.append(i)
print(l1)

#Method3.
l2=[i for i in range(1,11) if i%2==0]
print(l2)'''
    
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------>
#MODULE.....
#Libraries in python.
#Maths library.

#Method1.
'''import math
print(math.sqrt(3))'''

#Method2.
'''import math as m #This is known as allies.
print(m.sqrt(16))'''

#Method3.
'''from math import sqrt
print(sqrt(16))'''

#Method4.
'''from math import sqrt as s
print(s(25))'''


#Operating system.(cwd---> current working directory)
'''import os
os.getcwd()'''
##os.chdir(_)---> It is used to change current directory.

#Creating your own module.
'''st1-Make a New file (ex-ashu in python)
st2- Write some functions in above file.
st3- Reach the shell(>>>)
st4- Import filename (ex:- import ashu)
st5- Access each function of the file.
filename.functionname.
(ex-- ashu.sum(3,4), o/p=7)

example---->
import user_def_module_15jan
user_def_module_15jan.sum(9,99)
108
user_def_module_15jan.mul(99,99)
9801
user_def_module_15jan.divide(99,999)
0.0990990990990991'''


#PACKAGE----> When more than one modules are in any folder.



#==========================================================================>>

#String operation.

'''y="ashutosh"
print(y.capitalize())
print(y.casefold())
print(y.title())
print(y.index("t"))
print(y.swapcase())
print(y.find("o"))
print(y.rfind("t"))
print(y.count("s"))
print(y.replace("osh","iwari"))
print(y.split(","))
print(y.rsplit(",",1))
print(y.splitlines())
print(y.strip())

print(",".join(["a","b","c"]))
print(y.isalpha())
print(y.isdigit())
print("123ashu".isalnum())'''



'''l=['1','2','san','tan','5']
l1=l[0]
L1=int(l1)
l2=l[1]
L2=int(l2)
l3=l[4]
L3=int(l3)
s=L1+L2+L3
print(s)'''

'''l=['1','2','san','tan','5']
s=0
for i in l:
    if i.isdigit()=True:
        s=s+int(i)
print(s)'''

'''lst=[1,2,3];
print(lst.insert(1,99))
print(lst.remove(2))#Remove me element dete hai but pop me index value dete hai.
print(lst.pop(0)) #Pop jis item ko remove krta hai,usko store kar skte hai.
                               #Remove jis item ko remove krta hai usko store nhi kr skte hai.


#print(lst.index(0))
print(lst.sort())'''

'''
L=[1,2,3,4]
*a,b=L

print(a)
print(b)

*a,b,c=L
print(a)
print(b)
print(c)

*a,b,c,d=L
print(a)
print(b)
print(c)
print(d)
'''

def cal(x,y):
    s=x+y
    sub=x-y
    mul=x*y
    div=x/y
    return s,sub,mul,div
a,b,c,d=cal(3,4)
print(cal(3,4))


i=5
dir(i)
i='xyz'
dir(i)
i=[1,2,3]
dir(i)

#List & tuple me iter method milega but integer me nhi milegaa.
