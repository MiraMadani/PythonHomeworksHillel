h=int(input("Enter height:"))
w=int(input("Enter width:"))
s=h*w
# for i in range(1,h+1):
#     for j in range(1,w+1):
#         print("*",end="")
#     print()
# print()
# count=0
# k=0
# for i in range(1,s+1):
#     count+=i
#     if count > s:
#         k=i
#         break
#     print("*"*i)
#
# print()
# q=k
# while k!=0:
#     print("*"*(k-1))
#     k-=1

for i in range(1,h+1):
    if i==1 or i==h:
        print(""+ "*"*(h))
    else:
        print("*"+" "*(h-2)+"*")