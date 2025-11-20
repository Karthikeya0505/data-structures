def fact(n):
    if n==1 or n==0:
        return 1
    return n*fact(n-1)
print(fact(4))

def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    return fib(n-1)+fib(n-2)
print(fib(4))

def power(a,n):
    if n==0:
        return 1
    return a*power(a,n-1)
print(power(2,4))

def f(a,b):
    if (a==0):
        return b
    if (a%2==1):
        return 2*f((a-1)/2,b)
    return b+f(a-1,b)
print(f(15,10))
