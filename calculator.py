###calculate basic functions for the  given numbers. version 2 
x = float(input("enter first num = "))
y = float(input("enter second num = "))
a = x+y
b= x-y
c= x*y
d= x/y
e=x%y
f=x**y 
print(f"addition: {a} \nsubtraction : {b} \nmultiplication {c} \ndivision : {d} \nmodulus :{e} \nexponentiation {f}" , sep="\n")
 
#Write a function that accepts a list of numbers and returns the largest number without using max().
def largest_num(num):
    num.sort()
    return num[-1]
num = []
x = int(input("how many numbers you want to add ?"))
for i in range(x):
    val=(int(input("enter the numbers -----")))
    num.append(val)
L_N = largest_num(num)    
print ("list of numbers given:", num)
print("largest number", L_N)
#calculate perentage
def percentage(per):
    return per/100
    
per = []
x = float(input("ener the number to calcultae percentage = "))
per.append(x)

result = percentage(per[0])
print ("percentage :", result)
