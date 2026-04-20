from calculator import *

a = int(input("Enter a: "))
b = int(input("Enter b: "))
method = str(input("Enter your method :"))
if method == "sum":
    sum(a,b)
elif method == 'substract':
    substract(a,b)



print("Result = ", sum(a,b))