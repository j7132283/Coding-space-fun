string=input("Enter a string: ")
uc=0
lc=0
sc=0
dig=0
for i in string:
    if i.isupper():
        uc+=1
    elif i.islower():
        lc+=1
    elif i.isdigit():
        dig+=1
    else:
        sc+=1
print("The no.of uppercase are", uc)
print("The no.of lowercase are", lc)
print("The no.of digits are", dig)
print("The no.of special characters are", sc)
