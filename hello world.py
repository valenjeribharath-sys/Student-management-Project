'''
a=input("enter your burday date:")
b=input("enter your num1:")
c=input("enter your num2:")
print(a,b,c,end="\n")
print("appie burday bharath :")
a,b,c=input("enter the three values:").split()
print(a,b,c)


#print the arithematic operations using the input values


a,b=input("enter the two numbers:").split(",")
x=int(a)
y=int(b)
print("addition:",x+y, " ""subtraction:",x-y,  " ""multiplication:",x*y," "  "division:",x/y,sep="")

#using f string to print the name and age
a,b=input("enter the name and age:").split(",")
print(f"name{a}, age:{b}")





a=eval(input("enter the three numbers:"))
print(a)
a,b,c=input("enter the three values:").split(",")
d=int(a)+int(b)+int(c)
print(d)
a,b,c,d=eval(input("enter the four values:"))
print(a+b+c+d)

Write a program that asks the user for:

Name
Age
City

name = input("Enter your name: ")
age = input("Enter your age: ") 
city = input("Enter your city: ")
print("name :",name)
print("age :",age)
print("city :",city)
print(f"name: {name},age:{age},city:{city}",end="\n")



Ask the user to enter two integers and print:

First Number : 10
Second Number: 5

Sum          : 15
Difference   : 5
Product      : 50
Quotient     : 2.0

a,b=eval(input("enter the two  numbers:"))
print("sum :",a+b)
print("difference :",a-b)
print("product:",a*b)
print("quotient:",a/b)


#swapping two nums using temp variable
a=input("enter fst value :")
b=input("enter snd value :")
print(f" first value :{a},second value :{b}")
print("after swapping")
temp=a
a=b
b=temp
print(f" first value :{a},second value :{b}")

#swapping two nums with out using temp variable
a=eval(input("enter fst value :"))
b=eval(input("enter snd value :"))
print(f" first value :{a},second value :{b}")
print("after swapping")
b=a+b
a=b-a
b=b-a
print(f" first value :{a},second value :{b}")

# nested if statements...........
a=int(input("enter the first value :"))
b=int(input("enter the second value :"))
c=int(input("enter the third value :"))
if a<b and a<c:      #10,20,30   10,30,20   20,10,30  20,30,10   30,10,20   30,20,10  
    if b<c:
        print(a,b,c)
    else:
        print(a,c,b)
elif b<c and b<a:
    if a<c:
        print(b,a,c)
    else:
        print(b,c,a)
else:
    if a<b:
        print(c,a,b)
    else:
        print(c,b,a)

# using nested if create a simple calculator..............................


a,b=eval(input("enter the two values :"))
operator=input("enter operator :")
if operator == "+":
    print(a+b)
elif operator == "-":
    print(a-b)
elif operator == "*":
    print(a*b)
elif operator == "/":
    print(a/b)

#string slicing..........................................................
s="hello world" #01234_678910 ,  -11-10-9-8-7_-5-4-3-2-1
print(s[0])
print(s[0:5])
print(s[:-1])
print(s[::-1])
print(s[::-2])


#string concatenation



name=input("enter your name :")
age=int(input("enter your age"))
#print("my name is :"+name+"  "+  "my age is :" +str(age))
print(f"my name is : {name},my age is :{age}")




s="bharath"
print(len(s))
print(s.title())

city='london'
area='manchester'
adress= 20-49
print("city :"+city+" "+"area :"+area+" " +"adress :"+str(adress))
print("city :",city,"area :",area,"adress :",adress)

word="abcdefghijk"
print(word[:-1])


# string methods.........

#upper case
a=input("enter your name :")
print(a.upper())

#lower case
b=input("enter your city name :")
print(b.lower())

# title
c=input("enter what you want :")
print(c.title())

# strip
d="   Bharath  "
print(d.strip())

# length
e=input("enter the word to find its length :")
print(len(e))

#count
f="banana"
print(f.count("a"))

#replace
g="I love python"
print(g.replace(" "," -"))

# index print first letter
h="banana"
print(h.find("a"))

#index of last element r find
i="banana"
print(i.rfind("a"))

# split like commas and print list
j="apple,mango,banana"
print(j.split(","))

#seperated by spaces and join using -
k="I love python"
print(k.join("-"))

# swapcase
l="pyThOn"
print(l.swapcase())

#check its only alpha
m="python"
print(m.isalpha())

#check its only num
n="12345"
print(n.isdigit())

#check its alpha and num
o="python123"
print(o.isalnum())


#print vowels using input
a=input("enter input name :")
a2=a.lower()
a=a2.count("a")
b=a2.count("e")
c=a2.count("i")
d=a2.count("o")
e=a2.count("u")
print(f"no of vowels :{a+b+c+d+e}"      )

# print subject marks
a=eval(input("enter the maths marks :"))
b=eval(input("enter the science marks :"))
c=eval(input("enter the english marks :"))
d=a+b+c
e=(d/300)*100
print("total marks :",d)
print("average marks :",e)
if d>=250 :
    print("A grade")
elif d<250 and d>=200:
    print("B grade")
elif d<200 and d>150:
    print("C grade")
else:
    print("failed")

# print and check palindrome

a=input("enter a word :")
b=a[::-1]
if a==b:
    print(" its a palindrome ") 
else:
    print("its not a palindrome")



a=input("enter the three numbers")
print(a,sep="-")



#largest of three numbers
a,b,c=eval(input('enter the three largest numbers :'))
if a>b and a>c:
    print(a)
elif b>c and b>a:
    print(b)
else:
    print(c)
    


a,b,c,d=input("etr  :").split()
print(a,b,c,d,sep="-------")


#print leap year or not......................
a=eval(input("enter the year :"))
if a % 4 ==0 or a % 100==0:
    if a%400!==0:
        print(f"{a} Its not aleap year")
else:
    print(f"{a} Its not a leap year")

    

#WHILE CONDITIONS..........


#Print numbers from 1 to 20.

a=1
while a<=20:
    print(a)
    a+=1
print("thanks")

##Print numbers from 20 to 1....use input

a=eval(input("enter the number from where do you want to reverse :"))
while a>=1:
    print(a)
    a-=1
    



# Print all even numbers from 1 to 50.


a=1
while a<=50:
    if a%2==0:
        print(a)
    a+=1
print("good")


# Print all odd numbers from 1 to 50.

a=1
while a<=51:
    if a%3==0:
        print(a)
    a+=1
    

# Print the multiplication table of 7.
a=int(input("enter the num:"))
s=1
while s<=10:
    print(a,"x",s,"=",a*s)
    s+=1
  

# Find the sum of numbers from 1 to 100.
n=int(input("enter the num:"))
a=1
b=0
while a<=n:
    b=b+a
    a+=1
print(b)



#print ascii value..........
a=1
while a<=256:
    print(a,"-->",chr(a))
    a+=1



#Find the factorial of a given number.
n=int(input("enter a factorial :"))
b=1
while n>=1:
    b=b*n
    n-=1
print(b)

##Find the factorial of a given number. .Another Method..
n=int(input("enter the factorial num:"))
b=1
i=1
while i<=n:
    b=b*i
    i+=1
print(b)


#FOR LOOP..........
for i in range(0,5):
    print("bha")



#print acsii value using for loop........


for i in range(0,255):
    print(i,"--->",chr(i))
    

b="hello, world"
c=b.split()
for i in c:
    print(i,end=",")
    

a=11
for i in range(0,a):
    print(i)


#print tables.......
n=int(input("how many tables you want upto : "))
for i in range(1,n+1):
    for j in range(1,11):
        print(i,"x",j,"=",i*j)


# Find a Number using break...
n=int(input("enter the num upto 10 :"))
for i in range(1,11):
    if i==n:
        print(i,"found")
        break
    print(i)

# print n numbers using loop..
n=int(input("enter the num :"))
for i in range(1,n+1):
    print(i)


#calculate the sum of all natural numbers...

n=int(input("enter the num :"))
b=0
for i in range(1,n+1):
    b=b+i
print(b)


# print even numbers 1 to n....
n=int(input("enter the even numbers for upto :"))
b=0
for i in range(1,n+1):
    if i%2==0:
        b=b+i
print(b)


# print * from 1 to 5.......
for i in range(1,6):
    for j in range(i):
        print("*",end=" ")
    print()


# calculate the factorial of number...
n=int(input("enter the num of fact :"))
b=1
for i in range(1,n+1):
    b=b*i
print(b)


# fact

n=int(input("ent the fac :"))
b=1
for i in range(1,n+1):
    b=b*i
print(b)



# functons without parameters....ex1,ex2,ex,3


def bh():
    print("dhvvhsdh")
bh()

#print numbers 1 to 10
def num():
    for i in range(1,11):
        print(i)
num()

#print even numbers
def even():
     for i in range(1,11):
        if i%2==0:
            print(i)
even()



# function with parameters......

# adding two num
def add(a,b):
    print(a+b)
add(5,4)

#print even or odd...
def num(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
num(15)

# factorian of num
def fact(n):
    b=1
    for i in range(1,n+1):
        b=b*i
    print(b)
fact(5)

#largest of two nums
def large(a,b):
    if a>b:
        print(a)
    else:
        print(b)
large(11,10)

#revison problems till function................
# 1 . check the number odd or not
a=int(input("enter the number"))
if a%2!=0:
    print("its a odd number")
else:
    print("its not a odd number")

#2.reverse a string using word python
a="python"
print(a[::-1])

#Problem 3: Multiplication Table 5
a=int(input("enter the number 5 table through the input :"))
for i in range(1,11):
    print(a,"x",i,"=",a*i)

#Problem 4: Multiplication Table (1 to n)
a=int(input("enter the number 5 table through the input :"))
for i in range(1,a+1):
    for j in range(1,11):   
        print(i,"x",j,"=",i*j)
       
#Problem 4: Student Result
#Create a function student_result(m1, m2, m3).
def student_result():
    m1=int(input("enter the tel marks "))
    m2=int(input("enter the hin marks "))
    m3=int(input("enter the eng marks "))
    total=m1+m2+m3
    average=total/3
    print("total marks =",total)
    print("average =",int(average))
student_result()

#same function using the return...
def st_rs(m1,m2,m3):
    total=m1+m2+m3
    average=total/3
    return total,average
print("hello")
m1=int(input("enter the tel marks "))
m2=int(input("enter the hin marks "))
m3=int(input("enter the eng marks "))
total,average=st_rs(m1,m2,m3)
print("total =",total)
print("average =",average)
if average > 50:
    print("pass")
else:
    print("fail")

# factorial of a number
n=int(input("enter the number your are doing a factorial "))
b=1
for i in range(1,n+1):
    b=i*b
print(b)


#using function write a factorial and return
def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
fact(4)
print(fact(4))

#using return function find the area of circle

def area(r):
    radius =3.14*r*r
    return radius
a=area(1)
print(a)


#using recursive print 1 to n
def num(n):
    if n==0:
        return
    num(n-1)
    print(n)
num(5)
# using recurive print the reverse of a string
def rev(word):
    if word =="":
        return ""
    else:
        return rev(word[1:])+word[0]

print(rev("python"))

# count down using recursion
def count(n):
    if n ==0:
        print("done")
        return
    print(n)
    count(n-1)
count(5)

# note : return in recursive function its just stop the function instead of sending none value,,,,,;;;;;;;;;;;
#Problem 1: Sum of First n Numbers
a=int(input("enter a number of sum"))
b=0
for i in range(1,a+1):
    b=b+i
print(b)

#using recursion function sum of n numbers
def sum(n):
    if n==0:
        return 0
    else:
        return n+sum(n-1)
n=int(input("enefghj num :"))
print(sum(n))

def printDivisors(n):
    for i in range (1,n+1):
        if n%i==0:
            print(i,end=" ")
n=int(input("enter the disior number"))
printDivisors(n)

# using lambda function..
#adding two numbers
add= lambda a,b:a+b
print(add(5,5))
#squaring of a number..
sqr=lambda n:n*n
print(sqr(3))

#check the biggest number using lambda..
lg=lambda a,b: a if a>b else b
print(lg(10,1))

.............................................................................LIST....................................................

#Problem 1: Print all elements

#Create a list of 5 numbers and print each number using a for loop.
list=[1,2,3,4,5]
for i in list:
    print(i)

#Problem 2: Find the sum

#Find the sum of all numbers without using sum().
a=[3,4,5]
b=0
for i in a:
    b=b+i
print(b)

#Problem 3: Find the largest

#Find the largest number without using max().
numbers=[1,2,3,4,5]
largest=numbers[0]
for i in numbers:
    if i>largest:
        largest=i
print("largest=",largest)

#4. Count even numbers using list
list=[1,2,3,4,5,6]
count=0
for i in list:
    if i%2==0:
        count+=1
print(count)

#5. Count how many times 10 appears

list=[10,2,3,4,10,6,10]
count=0
for i in list:
    if i==10:
        count+=1
print(count)

....................................................Tuples.........................................................................................................

a=('a','b','c')
print(a[1])
a.append('d')

#tuple slicing..
slice=('bharath','shyam','pavan','vijay','ram')
print(slice[0:4:2])

numbers = (10, 20, 30, 40, 50, 60, 70, 80)
print(numbers[0:3])
print(numbers[2:6])
print(numbers[5:])
print(numbers[1:6])
print(numbers[0:7:2])
print(numbers[1::2])
print(numbers[::-1])
print(numbers[-1:-8:-2])
print(numbers[1:7])

#Problem 1: Remove duplicates
num={10,20,10,30,20,40,30}
print(num)


skills = {"Python", "Java", "SQL"}
skills.add("aws")
skills.remove("SQL")
print(skills)


#check member ship

languages = {"Python", "Java", "C++", "SQL"}
language="Python"
if language in languages:
    print("python is available")
else:
    print("python is not available")


#set operations..
a={1,2,3,4,5}
b={4,5,6,7,8}
print(a|b)
print(a&b)
print(a-b)
print(a^b)

#Level 3 — Real-time problems.....
python_students = {"Ravi", "Rahul", "Kiran", "Arjun"}
java_students = {"Rahul", "Kiran", "Suresh", "Vijay"}
print(python_students & java_students)
print(python_students - java_students)
print(java_students-python_students)
print(java_students|python_students)


# check the number armstrong or not....
number=int(input("enter a number you want to check :"))
string=str(number)#153
length=len(string)#3
total=0
for i in string:
    total=total+(int(i)**length)
if total==number:
    print(total,"is a armstrong number")
else:
     print(total,"is a not armstrong number")


#set membership..
list=[1,2,3,4,5]
print(2 in list)
set={1,3,4,5,6,9}
print(10 in set)
print(len(set))

#list comprehension...
list=[1,2,3,4,5,]
nlist=[]
for i in list:
    nlist.append(i*i)
print(nlist)

#. Separate even numbers into another list
list=[1,2,3,4,5]
nlist=[]
for i in list:
    if i%2==0:
        nlist.append(i)
print(nlist)

#using empty list print numbers upto n...
emp=[]
for i in range(1,6):
    emp.append(i)
print(emp,end="\n")

num=[i for i in range(1,6)]
print(num)

#using if statement run list...
num=[1,2,3,4,5,6]
list=[i for i in num if i %2==0]
print(list)


list=[1,2,3,4,5,6]
nlist=[]
for i in list:
    nlist.append(i*5)
print(nlist)

list=[1,2,3,4,5,6]
nlist=[i*5 for i in list]
print(nlist)

#using dictionaries...
d={1:"bharath",2:"loke",3:"pavan"}
for key in d.keys():
    print(key)

#using items to print
d={1:"bharath",2:"loke",3:"pavan"}
for key,values in d.items():
    print(key,values)

#count values greater thean 50...
marks = {
    "Maths": 75,
    "Python": 90,
    "English": 45,
    "Java": 80,
    "SQL": 40
}
count=0
for i in marks.values():
    if i>50:
        count+=1
print("total count =",count)
#Problem 10: Find highest marks and name
marks = {
    "Bharath": 85,
    "Rahul": 92,
    "Pavan": 78,
    "Loke": 95
}
highest=0
name=""
for i,j in marks.items():
    if j>highest:
        highest=j
        name=i
print("name :",name,"highest :",highest)

#Create a new list containing only the even numbers.
num=[1,2,3,4,5,6]
list=[i for i in num if i%2==0 ]
print(list)

#Create a tuple containing the double of each number.
num=(1,2,3,4,5,6)
tuple=tuple(i+i for i in num)
print(tuple)
#Create a set containing only the odd numbers.
num={1,2,3,4,5,6}
set={i for i in num if i %2!=0}
print(set)
#Create a dictionary where cube of a number
num={1,2,3,4,5,6}
cube={i:i**3 for i in num}
print(cube)

# find the min and maxlist of a num max=25,min=2
num=[15,2,7,25,10]
max=num[0]
min=num[0]
for i in num:
    if i>max:
        max=i
    if i<min:
        min=i
print("max =",max)
print("min =",min)

# use a for loop, print only the students who passed. marks>=50
marks = {
    "Bharath": 85,
    "Rahul": 45,
    "Pavan": 72,
    "Loke": 35,
    "Arjun": 90
}
for i,j in marks.items():
    if j>50:
        print(i)

python = {"Bharath", "Rahul", "Pavan", "Arjun"}
java = {"Rahul", "Pavan", "Loke", "Kiran"}
print(python&java)
print(python-java)
print(java-python)
print(python^java)
#Using list comprehension, create a list containing the squares of only the even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
list=[i*i for i in numbers if i%2==0]                                                                           
print(list)

Print students who passed (marks >= 50)
Find the student with the highest marks
Print the highest marks
output:

Passed:
Bharath
Pavan
Arjun

Highest:
Arjun
90

students = [
    {"name": "Bharath", "marks": 85},
    {"name": "Rahul", "marks": 45},
    {"name": "Pavan", "marks": 72},
    {"name": "Loke", "marks": 35},
    {"name": "Arjun", "marks": 90}
]

high=0
print("passed:")
for i in students:
    if i["marks"]>=50:
        print(i["name"])

    if i["marks"]>high:
        high=i["marks"]
print("highest:")
print(i["name"])
print(i["marks"])

marks = [65, 82, 45, 91, 73, 88]
#highest=91
marks[0]
for i in marks:
    if i < marks[0]:
        low = i
print(low)

# Create a tuple containing only the numbers greater than 25.

numbers = [10, 20, 30, 40, 50]

good = []

for i in numbers:
    if i > 25:
        good.append(i)

good = tuple(good)

print(good)
#Using a for loop, print only products costing more than ₹2000.
products = {
    "Laptop": 55000,
    "Phone": 25000,
    "Mouse": 500,
    "Keyboard": 1500
}
for i,j in products.items():
    if j >2000:
        print(i)
#dictionary comprehension
#{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
num={1,2,3,4,5}
dict={i : i*i for i in num}
print(dict)

# find the all sum number in given list
num=[10,20,30,40,50]
empty=0
for i in num:
    empty=empty+i
print(empty)

#create a nested function...........

def outer_function(a,b):# 10,5
    def addition(a,b):#10,5
        return a+b #15
    add=addition(a,b) #add=15
    return add+5 #20 return to outer function
result=outer_function(10,5)# result =20
print(result)

# assign a diiferent name to the function and call it through the new name
def old_name(name,age):
    print(name,age)
old_name("bharath",23)
new_name=old_name
new_name("madhu",23)

#nested function
x = 100
y=10
def outer():
    x = 200

    def inner():
        x = 300
        print(x)

    inner()
    print(x)

outer()
print(x)
print(y)

#Write a function outer() containing an inner function inner().
#Hello from outer
#Hello from inner
def outer():
    print("bharath")
    def inner():
        print("hello")
    inner()
outer()

#Inside it, create a nested function add() that returns the sum of a and b.
#Sum = 30
def outer(a,b):
    def add(a,b):
        return a+b
    result=add(a,b)
    print(result)
outer(15,15)

#3. Square and cube
def calculate(n):
    def square(n):
        return n*n
    def cube(n):
        return n**3
    sres=square(n)
    cres=cube(n)
    print(sres)
    print(cres)
calculate(2)

#Total = 240
#Average = 80.0
def marks(m1,m2,m3):
    def total():
        return m1+m2+m3
    def average():
        return total/3
    total=total()
    average=average()
    print("total =",total)
    print("average=",average)
marks(80,80,80)
#def person():

#Write a nested function where the inner function accesses a variable from the outer function.

Expected:

Name = Bharath
Age = 22

def outer():
    name="bharath"
    age=23
    def inner():
        print("name=",name)
        print("age=",age)

    inner()
outer()

#1. List of numbers

#Take 5 numbers from the user and store them in a list.

Then print:

All numbers
Even numbers
Odd numbers
Sum of all numbers
Expected output:

All numbers: [10, 15, 20, 25, 30]

Even numbers:
10
20
30

Odd numbers:
15
25

Sum: 100

#numbers=list(map(int,input("enter the numbers").split(",")))
numbers=list(map(int,input("enter the numbers").split(",")))
print("all numbers",numbers)
even=[]
odd=[]
sum=0
for i in numbers:
    sum=sum+i
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("even numbers",even)
print('odd numbers',odd)
print("sum",sum)



#using list and user input...
all_names=[]
names=input("enter the names :").split(",")
all_names=names
length=len(all_names)
print("all names",all_names)
print("name starting with b")
for i in all_names:
    if i[0]=="b":
        print(i)

print("total numbers",length)

#using lists......
num=[1,2,3]
num.append(4)
num[0]="bharath"
num[1]=1
num.remove(4)
num[2]=4
num.append(3)

print(num)

# creating a dictionary....
new={"name":"bharath","age":23,"marks":56}
# add a new item..
new["course"]="python"
#update a item name
new["name"]="lokesh"
#remove the item age
new.pop("age")
print(new.values())
print(new.keys())
print(new)



# normal if else statement..


marks=int(input("enter the marks"))
if marks>=95:
    print("good")
elif marks>=85:
    print("best")
elif marks>=75:
    print("super")
elif marks>=65:
    print("excellent")
else:
    print("fail")
    
# creating a dictionary in list
students = [
    {"name": "Bharath", "marks": 85},
    {"name": "Rahul", "marks": 45},
    {"name": "Pavan", "marks": 90}
]


for student in students:
     
    if student["marks"]>=90:
        print(student["name"],"excellent")
    elif student["marks"]>=80:
        print(student["name"],"good")
    else:
        print(student["name"],"fail")
'''