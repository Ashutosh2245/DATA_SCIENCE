#Day-10 (16/01/2025  ---  Thursday)

#WAP to add elements of a list using reduce function.

''''from functools import reduce
#y=reduce(name of fn, iterable)
l=[2,3,4,5]
def sumofno(a,b):
    return a+b
y=reduce(sumofno,l)
print(y)'''


#WAP to print average of numbers.
'''from functools import reduce
l=[2,3,4,5]
def avgofno(a,b):
    return (a+b)/4
y=reduce(avgofno,l)
print(y)'''


####SET.
'''s={1,2,3,4,5}
s.add(6)
print(s)

s.remove(6)
print(s)'''

#s.remove(6)
#print(s)    #=========> Error dega kyuki 6 pahle hi set se remove ho chuka hai.

'''s={1,2,3,4,5,6,7,8}
s.discard(8)
print(s)
s.discard(9)
print(s)

y=s.pop()
print(s)
print(y)

y=s.pop()
print(s)
print(y)

s.clear()
print(s)'''

'''s1={1,2,3,4,5,6,7}
s2={6,7,8,9,1,2,11,16}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))'''

#WAP to remove duplicate elements from list.

'''l=[1,2,3,1,2,3]
s=set(l)
print(s)
lst=list(s)
print(lst)'''


#Symmetric difference.=========> Common elements ko remove kar dega aur baki elements ka ek alag set bna dega.
'''s1={1,2,3,4,5,6}
s2={3,4,5,6,7,8}
print(s1.symmetric_difference(s2))'''

'''s1={1,2,3,4,5,6}
s2={3,4,5,6,7,8}
print(s1.issubset(s2))
s1={1,2,3,4,5,6,7,8,9,10}
s2={1,2,3,4,5}
print(s1.issubset(s2))
print(s2.issubset(s1))
print(s1.issuperset(s2))
print(s2.issuperset(s1))'''


##DICTIONARY.
'''my_dict={"name":"Alice","Age":25,"City":"New York"}
my_dict["name"]="Ashutosh"
my_dict["Age"]="19"
my_dict["City"]="Patna"
print(my_dict)'''


'''my_dict={"name":"Alice","Age":25,"City":"New York"}
for i in my_dict:
    print(i)'''

#Construct a dictionary using integer and float(Explicit Conversion)).
'''constructed_dict=dict(name="Bob",age=30)
print(constructed_dict)'''

#Add new key value pair.
'''my_dict={"name":"Alice","Age":25,"City":"New York"}
my_dict["Mobile_no"]=1234
print(my_dict)'''

'''d={'one':1,'two':2,'three':3}
print(d)
print(d.get('two',0)) #Agar value available hai to get keyword  us value ko return kar dega.
print(d.get('four',0))'''#Agar value available nahi hai to get keyword  zero(0) ko return kar dega.

'''d={'one':1,'two':2,'three':3}
print(list(d.keys())) #Keys ko list ke form me return karega.
print(list(d.values()))#Values ko list ke form me return karega.
print(list(d.items()))#Keys and values ko list ke form me return karegaa.'''

#WAP to print letters of a string in the form of dictionary.
'''str="helloworld"
d={}
for i in str:
    if i in d:
        d[i]=d[i]+1
    else:
        d[i]=1
print(d)'''
