#Membership operators.
'''print(1 in range(1,10))
print(10 in range (1,10))
print(5 in range (2,7))'''

'''s="Santosh"
print('t' in s)
print('t' in 'santosh')'''

'''print(10 in [1,2,5,10])
lst=[1,5,3,2]
print(3 in lst)
print(6 in (1,7,6,11))
print('s' in {'P','Q','R','T','S'})
print('S' in {'P','Q','R','T','S'})
print('a' in 'santosh')
print('b' in ['A','B','C','D'])'''
#print('P' in range('A','Z')) ---- False (This range is only for integers not for strings.)


'''print(5 in {1:'one',5:'five'})
print('one' in {1:'one',5:'five'})
print('e' in {1:'one',5:'five'})'''
#Dictionary is mapping type, so it checks only integer.


'''a=5
b=5
print(a is b) #a is b --> True, because the memory location of a and b is same.
print(id(a))
print(id(b))'''

'''a='san'
b='san'
print(a is b) #True, because memory location of a and b is same.
print(id(a))
print(id(b))'''

'''a=[1,2,3]
b=[1,2,3]
print(a is b) #If data type is mutable(changeable{ex:-list}), then values can be same but memory location cann't be same.

a=1000
b=1000
print(a is b)

c=10000
d=10000
print(c is d)


e=10000000
f=10000000
print(e is f)'''


'''a='santoshgupta'
print(a[3])
print(a[8])

b="ASHUTOSH TIWARI"
print(b[3])
print(b[9])
print(b[8])
print(b[0])

c="ABC_D"
print(c[3])'''


'''a="ASHUTOSHTIWARI"
print(a[0:3])
print(a[3:6])
print(a[8:14])


b="SANTOSH GUPTA"
print(b[3:6])
print(b[4:7])
print(b[3:6])
print(b[8:12])
print(b[8:13])
print(b[8: ])
#If we have to include last letter then we can use [8: ] instead of [8:13]
#If we have to include first letter then we can use [ :8] instead of [0:8]

print(b[0:1])
print(b[0:7])
print(b[ :7])
#Output of print(b[0:7]) and,print(b[ :7]) will be same.


#print(b[10:6]) ---> It'll not give output.
print(b[10:6:-1])#It'll print output,but in reversed form.
print(b[::-1])#It'll reverse the whole string.


print(b[0:13:2]) #It'll print every alternate letters.
print(b[0:13:1])#It'll print every letters.
print(b[0:13:3]) #It'll print every third letter.'''


'''d=[1,2,3,4]
print(d[::-1])''' #It'll reverse the order of elements in d.


#WAP to reverse a digit using string operation and add 10 in reversed number.
'''d=1234
s=str(d)
print(s)
s1=s[::-1]
print(s1)
i=int(s1)
print(i)
R=i+10
print(R)'''


#WAP to check that given string is pallandrom or not.
'''A=str(input("Enter the string:"))
B=A[::-1]
print(B)
print(A==B)

#Second method.
a=input("Enter the string:")
b=a[::-1]
print(a==b) #If output is true,then givem string will be pallandrom.'''


#WAP to add the digits of a given number.

'''d=123
R1=d%10
q1=d//10

R2=q1%10
q2=q1//10

R3=q2%10
q3=q2//10

S=R1+R2+R3
print(S)

#Method 2.  f  vvbbb       fgt        fgtb  tgf 
d=int(input("Enter the value os number:"))
a=str(d)
b=a[0]
c=a[1]
d=a[2]
e=int(b)
f=int(c)
g=int(d)
s=e+f+g
print(s)'''


#Slicing
#Negative slicing
'''a="SANTOSH GUPTA"
print(a[-3])
print(a[-5])
print(a[-10:-6])
print(a[3:-5])
print(a[-4:-10:-1])'''
#print(a[-4:-10]),it'll not give output because right to left slicing ke liye ek extra step karna hota hai.

#WAP to add the numbers given in a list.
'''lst=[1,2,3,4]
a=lst[0]
b=lst[1]
c=lst[2]
d=lst[3]
s=a+b+c+d
print(s)'''

#WAP to find the sum and product of lenghts of elements of given list.
'''lst=['san','man','ram']
a=len(lst[0])
b=len(lst[1])
c=len(lst[2])
s=a+b+c
p=a*b*c
print("Sum of lengths of elements of list:",s, "and", "Product of lengths of elements:",p)'''


#WAP to find a substring from a list using slicing.
'''lst=['san','tan','man','rahul','anjali']
a=lst[0:3]
print(a)'''

#WAP to find a substring from a tupple using slicing.
'''tup=('p','y','t','h','o','n')
tup1=tup[0:3]
print(tup1)'''

#WAP to find a substring from a set using slicing.
'''s={'a','b','c','d'}
s1=s[0:2]
print(s1)''' #It'll give error because set datatype is not subscriptable.


#WAP to remove space from string using strip function.
'''s= '     santosh'
p=s.strip()
print(p)'''

#WAP to form a list from string using split function.(This is not valid for integers).
'''a=input("Enter the no. that are separated by space:")
l=a.split()
print(l)

a=input("Enter the no. that are separated by comma:")
l=a.split(',')
print(l)'''

#WAP to join the string elements of a list using indexing.
'''l=['p','y','t','h','o','n']
l1=l[0]
l2=l[1]
l3=l[2]
l4=l[3]
l5=l[4]
l6=l[5]
s=l1+l2+l3+l4+l5+l6
print(s)'''


#WAP to join the string elements of a list using join function.
#Not separated
'''l=['P','Y','T','H','O','N']
r=''.join(l)
print(r)

#Separated by fullstop.
l=['P','Y','T','H','O','N']
r='.'.join(l)
print(r)

#Separated by comma.
l=['P','Y','T','H','O','N']
r=','.join(l)
print(r)

#Separated by star.
l=['P','Y','T','H','O','N']
r='*'.join(l)
print(r)'''


#WAP to print two strings in to single line.
#Gap between words.
print('Hello',end=' ')
print('San')

#Words separated by comma.
print('Hello',end=',')
print('San')

#No any gap between words.
print('Hello',end='')
print('San')


#WAP to interchange uppercase and lowercase alphabets.
s='santosh'
print(s.upper())

S="SANTOSH"
print(s.lower())

#WAP to replace any word using replace function.
s="I love c programming."
r=s.replace('c','python')
print(r)


#WAP to find that any word is present in string or not.
S="I Love Python"
t=S.find("Love")
print(t)



print(2**3*2)


#------------------------------------------------------------------------------------



#Python program to print Hello World.
print("Hello World")

#WAP for the addition of two numbers.
num1=int(input("Enter the val. of num1:"))
num2=int(input("Enter the val. of num2:"))
sum=num1+num2
print("Sum of given numbers:-",sum)

#WAP to raed two numbers  and print their quotients and remainder.
num1=int(input("Enter the val. of num1:"))
num2=int(input("Enter the val. of num2:"))
print(num1)
print(num2)
q=num1//num2
r=num%num2
s1=print("Quotient:",q,"and", "Remainder:",r)

#WAP to find average of three numbers.
num1=int(input("Enter the val. of num1:"))
num2=int(input("Enter the val. of num2:"))
num3=int(input("Enter the val. of num3:"))
s=num1+num2+num3
a=s/3
print("Average of numbers:",a)

#WAP to calculate sum of 5 subjects and find percentage(Max. marks for each subject is:-100)

sub1=int(input("Enter the value of sub1"))
sub2=int(input("Enter the value of sub2"))
sub3=int(input("Enter the value of sub3"))
sub4=int(input("Enter the value of sub4"))
sub5=int(input("Enter the value of sub5"))
sum=sub1+sub2+sub3+sub4+sub5
percentage=(sum*100)/500
print("The sum of subjectts:",sum )
print("The percentage of subjects:",percentage)

      


         
















