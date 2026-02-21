'''n1=int(input("Enter first no:-  "))
n2=int(input("Enter second no:-  "))
n3=int(input("Enter third no:-  "))
s=n1+n2+n3
print(s)
print(type(s))'''


### Printing the table of any number using for loop.

'''n=int(input("Enter the number:  "))
for i in range(n,(n*10)+1,n):
    print(i)'''


### Accessing the every letter of string using indexing.
'''str = input("Enter your string: ")
l=len(str)

for i in range(0,l):    ##Yaha range ko 0,l ke jagah sidhe l bhi le skte the kyuki sidhe l lene par bhi
      print(str[i])'''          ##range 0 se hi shuru hota hai.
                                          ##Yaha hamne l+1 nahi liya kyuki indexing to zero se shuru hoti hai
                                          ##aur length counting 1 se to is tarah string me agar 5 tak indexing ho
                                          ##rahi hai to uska length 6 hoga (index 0,1,2,3,4,5).
                                          ##Isliye range me +1 karne ki jarurat nahi hui.
   

### BREAK, CONTINUE & ELSE

'''for i in range(1,21):
    if i == 15:
        break
    print(i)


for i in range(1,21):
    if i == 15:
        continue
    print(i)


for i in range(1,21):
    if i == 15:
        print("Break executed.")
        break
    print(i)
else:
    print("Break is not executed.")'''
##Isme agar break chalega to else nhi chlega and vice versa


##Accept an integer and print hello world n times.
'''n = int(input("Enter the integer: "))
for i in range(1,n+1):   ## range ko (0,n) ya sidhe (n) bhi likh skte the.
    print("Hello world")'''

##Print natural numbers up to n.
'''n = int(input("Enter the number: "))
for i in range(1,n+1):
    print(i)'''


## Reverse for loop and print n to 1.
'''n= int(input("Enter the number: "))
for i in range(n,0,-1): ## Agar 1 tak jana hai to range 0 likhna padega and back jane ke liye -1 lenge.
    print(i)'''

## Take a number and print its table.
'''n=int(input("Enter your number: "))
for i in range (n,(n*10)+1,n):
    print(i)'''

## Take a number and print its table.
'''n=int(input("Enter your number: "))
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")'''

## sum up to n terms.
'''n=int(input("Enter the number: "))
s=0
for i in range(1,n+1):
    s += i
    ## print(s) -->> YE SAARE INTERMEDIATE STEPS KO BHI PRINT KRWA DEGA.
print(s)
print(f"your sum is {s}")'''

## Factorial of any number.
'''fact=1
n=int(input("Enter the number: "))
for i in range(1,n+1):
    fact *= i
print(f" factorial of {n} is {fact}")'''


# Print the sum of all even and even numbers in a range separately.

n=int(input("Enter the number: "))
for i in range(1,n+1):
    if i%2==0:
        print("Even numbers are : ")
        print(i)
    elif i%2==1:
        print("Odd numbers are: ")
        print(i)
    else:
        print("Try agaion")
    
