#count freqeuncy
text = input("Enter text: ")

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)


#merge two dict
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

merged = {**dict1, **dict2}

print(merged)


#print highest no. and name
marks = {
    "Rahul": 88,
    "Aman": 95,
    "Priya": 91
}

highest = max(marks, key=marks.get)

print("Top Student:", highest)
print("Marks:", marks[highest])

