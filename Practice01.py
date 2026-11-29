input_value=input("enter number: ")

number=int(input_value)
a=[]
b=[]
for i in range(len(input_value)):
  a.append(input_value[i])

for i in range(len(a)):
  b.append(int(a[i])**len(input_value))
result=sum(b)

if result==int(input_value):
 print(f"{result} is armstrong number")
else:
  print(f"{result} is not armstrong number")