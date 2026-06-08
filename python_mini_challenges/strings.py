
str=input("enter name")
reverse=str[::-1]

#for reverse
print("reverse string: ", reverse)

#for count vowels
count=0
for char in str.lower():
    if char in "aeiou":
        count+=1
print("total vowels:" , count)

# check palindrome
if str==reverse:
    print("yes is palindrome")
else:
    print("not palidrome")

#covert sentense case
print("sentesne case: ", str.capitalize())

#count word frequency
text=input("enter text: ")
words= text.lower().split()

frequency={}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency:")
for word, counts in frequency.items():
    print(word, ":", counts)

