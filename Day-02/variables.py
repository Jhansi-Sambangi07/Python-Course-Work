print("Assign multiple values to multiple variables")
num1, num2, num3 =10,20,30
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("all variables references are: ", id(num1), id(num2), id(num3))


print("assign single value to multiple variables")
num1=num2 =num3 =10
num2+1
print("number1 values", num1)
print("number2 values", num2+1)
print("number3 values", num3)
print("all variables reference are:", id(num1), id(num2+1), id(num3))

print("if values morethan 255")
num1, num2, num3 = 350,350,350
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("all variables references are: ", id(num1), id(num2), id(num3))


print("swapping two numbers ")
a, b =10,20
print("value a", a)
print("value b", b)
print(a,b, id(a),id(b))
a, b = b, a
print("after swapping")
print(a,b, id(a), id(b))
