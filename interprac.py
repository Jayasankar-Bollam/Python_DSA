num=131
temp=num
rev=0
while(temp>0):
    digit=temp%10
    rev=rev*10+digit
    temp=temp//10
print("palindrome"if rev==num else "not palindrome")



#armstrong

num=153
temp=num
total=0
digits=len(str(num))
while temp>0:
    digit= temp%10
    total+=digit**digits
    temp=temp//10
print("armstrong" if total==num else "not armstrong")



#remove duplicates in an array

arr=[1,4,5,3,5,6,3,6,5]
result=[]
for num in arr:
    if num not in result:
        result.append(num)
print(result)


for num in range(2,101):
    prime=True
    for i in range(2,num):
        if num%i==0:
            prime=False
            break
    if prime:
            print(num,end="")

            

arr=[1,4,5,3,5,6,3,6,5]
result=[]
for num in arr:
    if num not in result:
        result.append(num)
print(result)