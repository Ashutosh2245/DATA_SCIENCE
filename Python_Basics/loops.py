'''for i in range (1,11):
    print(i)'''

'''rows=5
for i in range(1,rows+1):
    for j in range(i):
        print("*", end =" ")
    print()'''


'''r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(i):
        print("*",end=" ")
    print()'''

'''r=int(input("Enter the number of rows: "))
for i in range(r,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()'''

'''r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(r - i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print("*",end="  ")
    print()

r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(r - i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()


r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(r - i):
        print(" ",end="  ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()


r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(r - i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print(k,end=" ")
    print()'''


'''r=int(input("Enter the number of rows: "))
for i in range(1,r+1):
    for j in range(1,i+1):
        print(j,end="")
    print()'''

'''r=int(input("Enter the number of rows: "))
num=1
for i in range(1,r+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num+=1
    print()'''

'''r =int(input("Enter the no. of rows: "))

for i in range(r,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()'''

'''* * * * * 
* * * * * 
* * * * * 
* * * * * 
* * * * * 
r=5;
for i in range(1,r+1):
    for j in range(r):
        print("*",end=" ")
    print()'''

'''* 
* * 
* * * 
* * * * 
* * * * * 
rows=5
for i in range(1,rows+1):
    for j in range(i):
        print("*",end=" ")
    print()'''


'''Enter the number of rows: 5
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 
rows = int(input("Enter the number of rows: "))
n=1
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(j,end=" ")
        n+=1
    print()'''

'''A 
A B 
A B C 
A B C D 
A B C D E

rows=5
for i in range(1,6):
    for j in range(1,1+i):
        print(chr(j+64),end=" ")
    print()
'''
    
'''A 
B B 
C C C 
D D D D 
E E E E E 
rows=5
for i in range(1,rows+1):
    for j in range (1,i+1):
        print(chr(i+64), end=" ")
    print()'''
    
'''   
* 
* * 
* * * 
* * * * 
* * * * * 
rows=5
for i in range(1,rows+1):
    for j in range(i):
        print("*",end=" ")
    print()'''


'''               * 
            * * 
         * * * 
      * * * * 
   * * * * * 
rows=5
for i in range(rows):
    for j in range(i,rows):
        print("  ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()'''

'''
*  *  *  *  *  
    *  *  *  *  
        *  *  *  
            *  *  
                *  
rows=5
for i in range(rows):
    for j in range(i):
        print("  ",end="  ")
    for k in range(i,rows):
        print("*",end="  ")
    print()
'''

