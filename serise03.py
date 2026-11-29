import math
import struct
#####################محاسبه تقسیم 2 عدد به روش تفریق عدد  کوچکتر از بزرگتر ################
# first= int(input("enter first number : "))
# a = first
# b = int(input("Enter second number: "))
# c = 1
# if a > b:
#     while True:
#         r = a - b
#         if r > b:
#             a = r
#             c += 1
#             print(a)
#             continue
#         else:
#             print(f"{first} = {c} * {b} + {r}")
#             break

#     print(f"{first} / {b} = {c}")
# else:
#     print("b can not divide a")

############### نمایش اعداد در ردیف و ستون
# for i in range(1, 9):
#     a = ""
#     b = 9 - i
#     for j in range(b, 0, -1):
#         a = a + f" {i} "
#     print(a)

################نمایش ضرب عدد وردی از 1 تا 10

# a = int(input("enter number:"))
# for i in range(1,11):
#     print(f"{a} * {i} = { a*i}")

##############محاسبه عدد p ###########

# n = int(input("enter number: "))
# a = 0
# for i in range(1, n +1):
#     b = 4* (-1)**(i+1)/ (2*i-1)
#     a = a + b
# print(a)

# ############################# نمایش مضرب های 1 تا 10 در در ردیف
# for i in range(1, 11):
#     a = ""
#     for j in range(1, i + 1):
#         c = j * i
#         a = a + f"  {c}   "
#     print(f" {a} ")

################## نمایش اعداد اول بین 2 عدد ورودی #################

# first = int(input("enter first number: "))
# second = int(input("enter second number: "))

# prim_numbers = []

# for j in range(first, second + 1):
#     jazer_number = int(math.sqrt(j))
#     a=[]
#     for i in range(2, jazer_number + 1):
#         if j % i == 0:
#             a.clear()
#             break
#         else:
#             a.append(j)
#     if a:
#       prim_numbers.append(j)
# print(prim_numbers)


#################### مشخص کردن معماری  محیط اجرای پایتون 
# bit = struct.calcsize("P")
# print(bit)
# if bit == 4:
#     print("Python is 32-bit")
# else:
#     print("Python is 64-bit")