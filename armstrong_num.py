num= int(input("Enter your number here:"))

sum=0
while num>0:
    temp=num
    digit=temp%10
    sum+=digit**3
    temp //=10

if num==sum:
    print(num,"is an Armstrong number.")
else:
    print(num,"is not an Armstrong number")