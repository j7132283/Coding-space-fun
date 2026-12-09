
#Program to find the multiples of a number(the divisor) out of given five number
'''print("Entre five numbers below")
num1=int(input("Enter first number:"))
num2=int(input("Entre second number:"))
num3=int(input("Enter third number:"))
num4=int(input("Enter fourth number:"))
num5=int(input("Enter fifth number:"))
divisor=int(input("Enter divisor number:"))
count=0
remainder=num1%divisor
print("Multiples of",divisor,"are:")
if remainder==0:
    count+=1
    print(num1,sep=", ")
remainder=num2%divisor
if remainder==0:
    count+=1
    print(num2,sep=", ")
remainder=num3%divisor
if remainder==0:
    count+=1
    print(num3,sep=", ")
remainder=num4%divisor
if remainder==0:
    count+=1
    print(num4,sep=", ")
remainder=num5%divisor
if remainder==0:
    count+=1
    print(num5,sep=", ")
print(count, "multiples of ", divisor,"found")'''

#Program to test the divisiblity of a number with anoter number.
'''num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
if num1%num2==0:
    print(num1,"is divisible by",num2)
else:
    print(num1,"is not divisible by",num2)'''


'''for i in range(1,7):
    for j in range(1,i+1):
        print(j,end="")
    print()'''

'''for i in range(65,80):
    for j in range(65,i+1):
        print(chr(j),end="")
    print()'''
for i in range(1,5):
    if i==2:
        print("*  Gay      *",end="")
    elif i==3:
        print("*   Tanish  *",end='')
    else:
        print("*************",end="")
    print()

