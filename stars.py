'''
    # star programs...........5*5
for i in range(5):
    for j in range(5):
        print("*",end="")
    print()

#ight angle triangle..
for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()
# normal doubt
for i in range(5,0,-1):
    for j in range(i):
        print("*",end="")
    print()
# increasing triangle
for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()
# decreasing triangle..
for i in range(5,0,-1):
    for j in range(i):
        print("*",end="")
    print()
# right aligned triangle..
n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*i)
# inverted right aligned triangle...
n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*i)
# pyramid..
n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
#inverted pyramid...
n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))
# diamond ...
n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
for i in range(4,0,-1):
    print(" "*(5-i)+"*"*(2*i-1))
#hollow square...
for i in range(5):
    for j in range(5):
        if i==0 or i==4 or j==0 or j==4:
            print("*",end="")
        else:
            print(" ",end="")
    print()
# middle star..
for i in range(5):
    for j in range(5):
        if i==2 and j==2:
            print("*",end="")
        else:
            print(" ",end="")
    print()

# cross star..

#
for i in range(5):
    for j in range(5):
        if (i == 0 and j == 0) or (i == 0 and j == 4) or (i == 1 and j == 1) or (i == 1 and j == 3) or (i == 2 and j == 2) or (i == 3 and j == 1) or (i == 3 and j == 3) or (i == 4 and j == 0) or (i == 4 and j == 4):
            print("*", end="")
        else:
            print(" ", end="")
    print()
'''
def add(a,b):
    '''this function is used for add'''
    return a+b
result=add(5,5)
print(result)
print(add.__doc__)


def greet(name):
    print(name)
    print("bharath")
greet()