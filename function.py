def plus(a, b):
    return a+b
def minus(a, b):
    return a-b
def multiply(a, b):
    return a*b
def divide(a, b):
    if b == 0:
        return "cannot divide by zero"
    return a/b  
def modulo(a, b):
    if b == 0:
        return "cannot divide by zero"
    return a%b

a =int(input("ป้อนตัวเลขที่ 1: "))
b =int(input("ป้อนตัวเลขที่ 2: ")) 
print(" addition: ", plus(a, b))
print(" subtraction: ", minus(a, b)) 
print(" multiplication: ", multiply(a, b))
print(" division: ", divide(a, b)) 
print(" modulo: ", modulo(a, b))