#1. Write a program to find the average of three numbers.
a=int(input("Enter the value of a"))
b=int(input("Enter the value of b"))
c=int(input("Enter the value of c"))
s=a+b+c
avg=(s)/3
print(f"avg of {a} {b} and {c} is {avg}")
#print(avg)



#2. Write a program to calculate sum of 5 subjects and find percentage.
sub1=int(input("Enter the value of sub1"))
sub2=int(input("Enter the value of sub2"))
sub3=int(input("Enter the value of sub3"))
sub4=int(input("Enter the value of sub4"))
sub5=int(input("Enter the value of sub5"))
sum=sub1+sub2+sub3+sub4+sub5
percentage=(sum*100)/500
print("The sum of subjectts:",sum )
print("The percentage of subjects:",percentage)



#3.Write a program to find the gross salary.
basic=int(input("Enter the value of basic"))
da=(20*basic)/100
hra=(25*basic)/100
allow=(80*basic)/100
pf=(10*basic)/100
grosssal=(basic+da+hra+allow-pf)
print("Gross salary:", grosssal)



#4. WAP to calculate the area of circle.
radius=int(input("Enter the value of radius"))
area= radius**2*3.14
print("Area of circle:", area)




#5. WAP to calculate the area of rectangle.
l=int(input("Enter the value of l"))
b=int(input("Enter the value of b"))
area=l*b
print("Area of rectangle:", area)



#6. WAP to calculate the area of a square.
side=int(input("Enter the value of a side"))
area=(side**2)
print("Area of square:", area)
      

#7. WAP to calculate area and circumference of circle.
radius=int(input("Enter the value of radius"))
a=3.14*(radius**2)
c=2*3.14*radius
print("Area of circle:",a)
print("Circumference of circle:",c)



#8. WAP to calculate area of scalene triangle.
a=int(input("Enter the value of a"))
b=int(input("Enter the value of b"))
c=int(input("Enter the value of c"))
s=(a+b+c)/2
area=(s*(s-a)*(s-b)*(s-c))**0.5
print("Area of scalene triangle:",area)


#9. WAP to calculate area of right angle triangle.
b=int(input("Enter the value of b"))
h=int(input("Enter the value of h"))
area=(b*h)/2
print("Area of right angle triangle:",area)



#10. WAP to find the area of trapezium.
a=int(input("Enter the value of a"))
b=int(input("Enter the value of b"))
h=int(input("Enter the value of h"))
area=((a+b)*h)/2
print("Area of trapezium:", area)




      




