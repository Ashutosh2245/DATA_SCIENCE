#WAP to print up to 2 decimal places of a float number.

'''a=3.572356
print(f"{a:.2f}")
print(f"{a:.4f}")
print(f"{a:.6f}")
print(f"{a:.5f}")'''

#Conditional statement(Decision making)

'''a=int(input("Enter a number:"))
if(a>5):
    print("Hello")
    print("Ashutosh") #In this case both statements are the body of if statement.



a=int(input("Enter a number:"))
if(a>5):
    print("Hello") #In this statement only first statement is conditional statement,means body of if statement.
print("Ashutosh")'''


#Example on if statement.
'''a=int(input("Enter a number:"))
if(a==7):
   c=a+5
   print(c)
   print("Hello")
print("NIET")
print("Santosh")'''

#Example of logical operator and.
'''a=int(input())
b=int(input())
if(a==5 and b>3):
    print("Value of a is 5 & value of b is 3")
print("NIET")
print("Hello")'''

#Example of logical operator or.
'''a=int(input())
b=int(input())
if(a==5 or b>3):
    print("Value of a is 5 & value of b is 3")
print("NIET")
print("Hello")'''

#WAP to check that given number is even or odd,using if statement only.
'''a=int(input())
if(a%2==0):
    print("Even")
if(a%2==1):
    print("Odd")
print(a)'''

#WAP to check that given number is even or odd,using if  and else statement     .
'''a=int(input("Enter a number:"))
if(a%2==0):
    print('Even')
else:
    print("Odd")
print("Hello")'''
    
    
'''a=int(input("enter the value of age:"))
if(a>=18):
    print("You are eligible of voting.")
else:
    print("You are not eligible for voting.")'''


'''p=int(input("Enter the marks obtained in Physics:"))
c=int(input("Enter the marks obtained in Chemistry:"))
m=int(input("Enter the marks obtained in Mathematics:"))
T=p+c+m
P=(T*100)/300
if(P>=85):
    print("You are eligible for computer science.")
else:
    print("You are not eligible for computer science.")'''


#WAP to find the greater number from two given numbers.
'''a=int(input("Enter a number1:"))
b=int(input("Enter a number2:"))
if(a>b):
    print("a is greater than b.")
    #or, print(f"{a} is gr.")
else:
    print("b is greater than a.")
    #or,print(f"{b} is gr.")'''


'''p=int(input("Enter the marks obtained in Physics:"))
c=int(input("Enter the marks obtained in Chemistry:"))
m=int(input("Enter the marks obtained in Mathematics:"))
g=str(input("Enter your Gender:"))
T=p+c+m
P=(T*100)/300
if((P>=95 and g=='M') or (P>=90 and g=='F')):
    print("You are eligible for admission.")
else:
    print("You are not eligible for admission.")'''


#WAP to find that given number is divisible by 3 and 5 both or not.
'''num=int(input("Enter the value of num:"))
if(num%3==0 and num%5==0):
        print("Num is divisible by 3 and 5 both.")
else:
    print("Num is not divisible by 3 and 5 both.")'''

#WAP to find that given number is divisible by either 3 or 7 or not.
'''num=int(input("Enter the value of num:"))
if(num%3==0 or num%7==0):
        print("Num is divisible either 3 or 7.")
else:
    print("Num is not divisible by 3 or 7.")'''

#WAP to find greatest number from three given numbers using if statement only.
'''a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))

if(a>b and a>c):
    print("a is greatest.")
if(c>b and c>a):
    print("c is greatest.")
if(b>a and b>c):
    print("b is greatest.")'''


#WAP to find greatest number from three given numbers using if and else statement.
'''a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))
if(a>b):
    if(a>c):
        print("a is greatest.")
    else:
        print("c is greatest.")
else:
    if(b>c):
        print("b is greatest.")
    else:
        print("c is greatest.")'''

#WAP to find that given year is leap year or not using if and else statement.
'''y=int(input("Enter the value of year:"))
if(y%400==0):
    print("y is a leap year.")
else:
    if(y%100==0):
        print("y is not a leap year.")
    else:
        if(y%4==0):
            print("y is a leap year:")
        else:
            print("y is not a leap year:")'''


#WAP to find that given letter is vowel or not.
'''lst=['a','e','i','o','u','A','B','C','D','E']
l=input("Enter the letter:")
if(l in lst):
    print("l is vowel.")
else:
    print("l is not vowel.")


#Method2.
a=input("Enter the letter:")
if(a in 'aeiouAEIOU')==True:
    print("a is vowel.")
else:
    print("a is not vowel.")


#Method3.
a=input("Enter the letter:")
b=a.lower()
if((b=="a")or(b=="e")or(b=="i")or(b=="o")or(b=="u")):
    print("Alphabet is Vowel.")
else:
    print("Alphabet is not vowel/Consonant.")'''






      






   
