#global & local variables
#first case of golbal variable
'''a=3
def check1():
    print("inside the value is",a)
check1()
print("outside the value is",a)'''
#second case of global variable'''
'''a=2
def check2():
    a=5
    a=a**2
    print("the inside the value is",a)
check2()
print("the outside the value is",a)'''
#third case of both local and global variables
'''a=4
b=6
def check3():
    a=5
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("b value is",b)

check3()
print("a value is",a)
print("b value is",b)'''

#usage of global keyword
'''a=5
def final():
    global a,b
    print("inside value is",a)
    a=10
    print("updated value is",a)
    b=15#local variable
    b+=a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

#generators
#a=[expr for var in collection/range]
'''a=[i for i in range(21)]
print(a)
print(type(a))

a=(i for i in range(21))
print(*a)
print(type(a))

a=(i for i in range(21))
print(list(a))
print(type(a))

a=(i for i in range(21))
print(tuple(a))
print(type(a))

a=(i for i in range(21))
print(set(a))
print(type(a))'''

'''a,b=[int(x) for x in input("enter the numbers").split(",")]
def check(a,b):
    while a<b:
        yield(a)
        a=a+1
        yield(a)

print(*check(a,b))'''

'''a,b=[int(x) for x in input("enter the numbers").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        yield(a)

print(*check(a,b))'''

'''a,b=[int(x) for x in input("enter the numbers").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
        

print(check(a,b))'''

#examples of return and yield
'''def mygen():
    #return "python"
    #return "java"
    #return "DSA"
    return "java","python","DSA"
print(*mygen())'''

def mygen():
    yield "vja"
    yield "vzg"
    yield "hyd"
print(*mygen())

#next
d=mygen()
print(next(d))
print(next(d))
print(next(d))



        

    
