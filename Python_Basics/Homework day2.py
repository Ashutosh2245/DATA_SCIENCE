#1.WAP to find the area of rhombus.
d1=int(input("Enter the value of  diameter 1:"))
d2=int(input("Enter the value of diameter 2:"))
area=1/2*(d1*d2)
print("Area of Rhombus:", area, "sq units")

#2.WAP to find the area of parallelogram.
b=int(input("Enter the value of base:"))
h=int(input("Enter the value of height:"))
area=b*h
print("Area of Parallelogram:", area, "sq units")

#3.WAP to find the surface area and volume of cube.
a=int(input("Enter the value of side length:"))
s=6*(a)**2
v=(a)**3
print("Surface Area of cube:",s ,"sq units", "and", "Volume of cube:",v,"cube units" )


#4.WAP to find the surface area and volume of cuboid.
l=int(input("Enter the value length:"))
b=int(input("Enter the value breadth:"))
h=int(input("Enter the value height:"))
s=2*((l*b)+(b*h)+(l*h))
v=l*b*h
print("Surface Area of cuboid:",s ,"sq units", "and", "Volume of cuboid:",v,"cube units" )


#5.WAP to find the surface area and volume of cylinder.
r=int(input("Enter the value radius:"))
h=int(input("Enter the value height:"))
csa=2*3.14*(r*h)
tsa=2*3.14*r*(r+h)
v=3.14*(r**2)*h
print("Curved Surface Area of cylinder:",csa,"sq units", "    ", "Total surface area of cylinder:",tsa,"sq units", "    ","and","    ", "Volume of cylinder:",v,"cube units" )

#6.WAP to find the surface area and volume of cone.
l=int(input("Enter the value slant height:"))
r=int(input("Enter the value of radius:"))
h=int(input("Enter the value of height:"))
csa=3.14*r*l
tsa=(3.14*r)*(r+l)
v=(1/3)*3.14*(r**2)*h
print("Curved Surface Area of cone:",csa,"sq units", "    ", "Total surface area of cone:",tsa,"sq units", "    ","and","    ", "Volume of cone:",v,"cube units" )

#7.WAP to find the surface area and volume of sphere.
r=int(input("Enter the value of radius:"))
s=4*3.14*(r)**2
v=(4/3)*3.14*(r)**3
print("Surface Area of sphere:",s ,"sq units", "and", "Volume of sphere:",v,"cube units" )


#8.WAP to find the perimeter of a circle, rectangle and triangle.
r=int(input("Enter the value of radius:"))
l=int(input("Enter the value of length:"))
b=int(input("Enter the value of breadth:"))
a=int(input("enter the value of side length:"))
p1=2*3.14*r
p2=2*(l+b)
p3=3*a
print("Perimeter of circle:",p1,"     ", "Perimeter of rectangle:",p2,"       ", "and", "     ","Perimeter of triangle:",p3)


#9.WAP to Compute Simple Interest.
p=int(input("Enter the value of principal:"))
r=int(input("Enter the value of rate:"))
t=int(input("Enter the value of time:"))
SI=(p*r*t)/100
print("Simple interest:","Rs.",SI,)



#10.WAP to Convert Fahrenheit temperature in to Celsius.
F=float(input("Enter the value of temperature in to Fahrenheit:"))
C=(5/9)*(F-32)
print("Temperature in Celcius:",C)

#11.WAP to swap the values of two variables.
f=int(input("Enter the value of f:"))
g=int(input("Enter the value of g:"))
print("value of f before swap:",f)
print("value of g before swap:",g)
t=f
f=g
g=t
print("value of f After swap:",f)
print("value of g After swap:",g)


#12.WAP to swap the values of two variables without using third variable.
h=int(input("Enter the value of h:"))
i=int(input("Enter the value of i:"))
print("value of h before swapping:",h)
print("value of i before swapping:",i)
h=h+i
i=h-i
h=h-i
print("value of h After swapping:",h)
print("value of i After swapping:",i)







