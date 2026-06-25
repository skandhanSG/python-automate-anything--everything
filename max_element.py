a = list(map(int,input("Enter the group of numbers:").split()))

ele = a[0] 

for i in range (len(a)):
    if ele<a[i]:
        ele = a[i]

print("The maximum element is:", ele)


