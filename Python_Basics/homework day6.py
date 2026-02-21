
#1. Generate a list of prime numbers.
n=int(input("num:"))   
def prime_numbers(n):
    primes = []
    for i in range(2, n + 1):
        for j in range(2, int(i ** 0.5) + 1):
            if i%j == 0:
                break
        else:
            primes.append(i)
    return primes

prime_list = prime_numbers(n)
print(prime_list)


 #2. Check Armstrong Number Write a function is_armstrong(num) that checks if a number is an Armstrong number   


n=int(input()) 
s = n 
b = len(str(n))
sum1 = 0
while n != 0:
	r = n % 10
	sum1 = sum1+(r**b)
	n = n//10
if s == sum1:
    print("The given number", s, "is armstrong number")
else:
    print("The given number", s, "is not armstrong number")

#3.  Write a function convert_temperature(temp, to_scale) that converts a temperature from Celsius to Fahrenheit or Fahrenheit to Celsius. 

def convert_temp(scale=None, source_temp=None):
    if scale == "F":
        return(source_temp - 32.0) * (5.0/9.0)
    elif scale == "C":
        return(source_temp * (9.0/5.0)) + 32.0
    else:
        print("Needs to be F or C!")

scale = input("Select F or C: " )
source_temp = int(input("What is the temperature: " ))
m = convert_temp(scale, source_temp)
print(source_temp, "degrees", scale, "is", m, "degrees", scale)


#4. .Write a function find_divisors(num) that returns a list of all divisors of a given number.

def findDivisors(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)
num = int(input("Please enter any integer to find divisors = "))
findDivisors(num)


#5. Write a function is_perfect(num) to check whether a number is a perfect number.
n=int(input("Number:"))
def perfect_number(n):
    sum = 0
    for x in range(1, n):
        if n % x == 0:
            sum += x
            return sum == n
        print("perfect_number") 

#6.Check if Two Strings are Anagrams: Write a function are_anagrams(s1,s2) to check if two strings are anagrams of each other.
def check(s1, s2):
    if(sorted(s1)== sorted(s2)):
        print("The strings are anagrams.") 
    else:
        print("The strings aren't anagrams.")
s1 ="listen"
s2 ="silent" 
check(s1, s2)

#7.Find the Longest Word in a Sentence using function.

def longestWordLength(string):
    length = 0

    for word in string.split():
        if(len(word) > length):
            length = len(word)
    
    return length
string = "I am a student"
print(longestWordLength(string))


#8.Check for Strong Number using function.
def is_strong(n):
    digits = [int(d) for d in str(n)]
    factorial_sum = 0
    for d in digits:
        f = 1
        for i in range(1, d+1):
            f *= i
            factorial_sum += f
            if factorial_sum == n:
                return "Yes"
            else:
                return "No"
n=int(input("Number:"))
print(is_strong(n))

 #9.Write a program to find the factorial of given number using function.
def factorial(n):
    return 1 if (n==1 or n==0) else n * factorial(n - 1)
num = int(input("Number:"))
print("Factorial of",num,"is",factorial(num))

 #10. Write a program using function to Find the Average of Three Numbers.
def average(n_one, n_two, n_three): 
  avg = (int(n_one) + int(n_two) + int(n_three))/3
  return (avg)

n_one = int(input("Enter number one:"))
n_two = int(input("Enter number two:"))
n_three = int(input("Enter number three:"))
average = ( n_one+ n_two + n_three ) // 3
print (average)

 #11. Write a program using function to Calculate Sum of 5 Subjects and Find Percentage.
def percentage(m1, m2,m3,m4,m5):
  sum1=(int(m1) + int(m2) + int(m4) +int(m4) +int(m5))
  percentage = ((int(m1) + int(m2) + int(m4) +int(m4) +int(m5))*100)/500
  return (percentage)
  return (sum1)


m1 = int(input("marks in sub1:"))
m2 = int(input("marks in sub2:"))
m3= int(input("marks in sub3:"))
m4= int(input("marks in sub4:"))
m5= int(input("marks in sub5:"))
sum1=(int(m1) + int(m2) + int(m4) +int(m4) +int(m5))
percentage = ((int(m1) + int(m2) + int(m4) +int(m4) +int(m5))*100)/500
print("sum:",sum1)
print ("Percentage:",percentage)



 #12. Write a program using function to Calculate Area of Circle.
def area_of_circle(r):
    return 3.14*r*r
r = float(input("Radius:"))
area_of_circle=3.14*r*r
print("Area of circle:",area_of_circle,"sq. units")

 #13. Write a program using function to Calculate Area of Rectangle.
def area_of_rectangle(l,b):
    return l*b
l = int(input("Length:"))
b=int(input("Breadth:"))
area_of_rectangle=l*b
print("Area of Rectangle:",area_of_rectangle,"sq. units")

#14. Write a program using function to Calculate Area and Circumference of Circle.
def area_of_circle(r):
    return 3.14*r*r
r = float(input("Radius:"))
area_of_circle=3.14*r*r
print("Area of circle:",area_of_circle)

def circumference_of_circle(r):
    return 2*3.14*r
r = float(input("Radius:"))
circumference_of_circle=2*3.14*r
print("Circumference of circle:",circumference_of_circle)

	
		
	
		



