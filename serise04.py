###########################مشخص نمودن ارمسترانگ بودن یک عدد

# input_value=input("enter number: ")

# number=int(input_value)
# a=[]
# b=[]
# for i in range(len(input_value)):
#   a.append(input_value[i])

# for i in range(len(a)):
#   b.append(int(a[i])**len(input_value))
# result=sum(b)

# if result==int(input_value):
#  print(f"{input_value} is armstrong number")
# else:
#   print(f"{input_value} is not armstrong number")


###################پیدا کردن بزرگترین عدد بین 10 عدد ورودی
# numbers=[]
# c=0
# a=True
# while a:
#     number=int(input("enter number"))
#     numbers.append(number)
#     c +=1
#     if c>=10:
#         a=False

# max_number=max(numbers)
# print(f" {max_number} ")

###################### محاسبه فاکتوریل
# sum = 0
# before = 1
# for i in range(2, 21):
#     result = i * before
#     before = result
#     c = result * (-1) ** (i - 1)
#     sum = sum + c
#     print(f" {i}!= {result}==> {c}")
# print(sum)


first_number = int(input("Enter m: "))
second_Number = int(input("Enter n: "))

result = 1

for i in range(second_Number):
    b = 0

    for j in range(first_number):
        b += result
        print(b)
    result = b
    print(result)
print(result)
