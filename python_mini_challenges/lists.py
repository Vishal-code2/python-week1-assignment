num = [12, 45, 3, 89, 23, 3]

largest = max(num)
smallest = min(num)
unique=list(set(num))

print("Largest:", largest)
print("Smallest:", smallest)
print(unique)

even=0
odd=0
for n in num:
    if (n%2==0):
        even+=1
    else:
        odd+=1

print("count even",even)
print("odd even",odd)