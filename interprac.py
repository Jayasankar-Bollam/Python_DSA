# num=131
# temp=num
# rev=0
# while(temp>0):
#     digit=temp%10
#     rev=rev*10+digit
#     temp=temp//10
# print("palindrome"if rev==num else "not palindrome")



# #armstrong

# num=153
# temp=num
# total=0
# digits=len(str(num))
# while temp>0:
#     digit= temp%10
#     total+=digit**digits
#     temp=temp//10
# print("armstrong" if total==num else "not armstrong")



# #remove duplicates in an array

# arr=[1,4,5,3,5,6,3,6,5]
# result=[]
# for num in arr:
#     if num not in result:
#         result.append(num)
# print(result)


# for num in range(2,101):
#     prime=True
#     for i in range(2,num):
#         if num%i==0:
#             prime=False
#             break
#     if prime:
#             print(num,end="")

            

# arr=[1,4,5,3,5,6,3,6,5]
# result=[]
# for num in arr:
#     if num not in result:
#         result.append(num)
# print(result)


# n=10
# a,b=0,1
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b


# a=24
# b=36
# while b!=0:
#     a,b=b,a%b
# print(a)

# #count vowels in an string

s="sankar"
count=0
for ch in s.lower():
    if ch in "aeiou":
        count+=1
    print(count,end=" ")



# s="SANKAR"
# count=0
# for ch in s.upper():
#     if ch in "AEIOU":
#         count+=1
#     print(count)