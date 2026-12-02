num = 1
str1 = 'hello'
str2 = 'world'
numDec = 1.1
bol = True
a,b,c = 1,2,3 #Multiple assignment
result = None #similar to null in SQL and has no value. This can also be used to initiate the variable 

print('The value of num is', num)
print('the value of str is',str1)
print('the value if decimal number is',numDec)
print('the value of boolen number is', bol)
print('the value of a,b and c are', a,b,c)
print('String concatenation of str and str1', str1+str2)
print('value of result is', result)
result = 1
print('value of result post reassignment', result)

#type checking
print('The data type of numDec',type(numDec))
print('The data type of bol is ',type(bol))

#type casting
age = str(10)
print("the data type of age is ", type(age))
totalAge = int(age)+10 
print('the data type and value of totalAge is ', type(totalAge), totalAge)

#swapping values
x,y = 10, 20
print('The value of x =',x ,' and y =',y)
x,y = y,x 
print('The value of x =',x ,' and y =',y)



