#JAI MAA BHAWANI.

#DAY 11.

'''
l1=['san','Tan','Ban']
l2=[40,30,20]
d=dict(zip(l1,l2))
print(d)

d={}
for i  in range(1,6):
    d[i]=i**3
print(d)

'''


#MANAGING FILES IN PYTHON.
#f=open(path,mode)
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read()
#print(l)
#f.close()


#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read(4)
#print(l)
#f.close()

#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read(9)
#print(l)
#f.close()

#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read(26)
#print(l)
#f.close()

#Find number of characters including spaces,commas and fullstops.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read()
#c=0
#for i in l:
   # c=c+1
#print(c)
#f.close()

#Find number of characters excluding spaces,commas and fullstops.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read()
#c=0
#for i in l:
  #  if (i!='' or i!='.'):
    #    c=c+1
    #else:
      #  c=c
        #print(c)
#f.close()

#Find number of words.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read()
#p=l.split()
#print(len(p))
#f.close()

#Print only digits.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.read()
#for i in l:
  # if i.isdigit()==True:
    #    print(i,end=' , ')
#f.close()


#Print any line of the text.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l1=f.readline()
#l2=f.readline()
#print(l1)
#print(l2)
#f.close()

#Print total lines.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.readlines()
#print(l)
#f.close()


#Find total number of lines.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l=f.readlines()
#print(len(l))
#f.close()


#==============>>>Writing mode<<<==============#

#Writing mode(Write something in file -- But isme output nahi aayega) 
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","w")
#f.write("Jay mata di")
#f.close()

#Insertion of a list in the file.
#l=["My name\n","My class\n"]
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","w")
#f.writelines(l)
#f.close()

#Creating a new file.
#l=["My name\n","My class\n"]
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\raghav.txt","w")
#f.writelines(l)
#f.close()

#==============>>>Append mode<<<==============#
#Adding few more texts using append.
#f=open(r"C:\Users\Ashutosh Kumar\Desktop\raghav.txt","a")
#f.write("Jay Bajarangbali")
#f.close()

#Copy data from one file to another file.
#f1=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l1=f1.read()
#f2=open(r"C:\Users\Ashutosh Kumar\Desktop\raghav.txt","w")
#f2.write(l1)
#f1.close()
#f2.close()


#Read the copied data. 
#f1=open(r"C:\Users\Ashutosh Kumar\Desktop\raghav.txt","r")
#l=f1.read()
#print(l)
#f1.close()

#Copy the datas of two given files in the third file.

#f1=open(r"C:\Users\Ashutosh Kumar\Desktop\ram.txt","r")
#l1=f1.read()
#f2=open(r"C:\Users\Ashutosh Kumar\Desktop\raghav.txt","r")
#l2=f2.read()
#f3=open(r"C:\Users\Ashutosh Kumar\Desktop\raja.txt","a")
#f3.write(l1)
#f3.write(l2)


#f1.close()
#f2.close()
#f3.close()

#Print third file.

#f1=open(r"C:\Users\Ashutosh Kumar\Desktop\raja.txt","r")
#l=f1.read()
#print(l)
#f1.close()


#Critical statement.
'''a=5
b=0
try:
    print(a/b)
except Exception as e:
    print(e)

a=5
b=10
try:
    print(a/b)
except Exception as e:
    print(e)'''

a=int(input("number1: "))
b=int(input("number2: "))

try:
    print(a/b)
except Exception:
    print("can't divide by zero")
else:
    print("All is well")
finally:
    print("Thanks")
