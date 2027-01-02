num = 7

for i in range(1, 11):
    print(num, "x", i, "=", num * i)    

num = 18
temp = num
total = 0

while temp > 0:
    total += temp % 10
    temp //= 10

if num % total == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")

numbers = [1, 2, 3, 5, 6, 7]

n = 7
expected = n * (n + 1) // 2
actual = sum(numbers)

missing = expected - actual

print("Missing number:", missing)    

celsius = 37

fahrenheit = (celsius * 9/5) + 32

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)

word = "programming"
frequency = {}

for ch in word:
    frequency[ch] = frequency.get(ch, 0) + 1

print(frequency)

numbers = [12, 45, 23, 67, 34]

numbers.remove(max(numbers))
print("Second largest:", max(numbers))

students = {
    "Asha": 85,
    "Ravi": 92,
    "Meena": 78,
    "Kiran": 88
}


sentence = "python is easy and python is powerful"
words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:")
for word, count in frequency.items():
    print(word, ":", count)
    
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()    


message = "python is fun"
encoded = ""

for letter in message:
    encoded += chr(ord(letter) + 2)

print("Encoded message:", encoded)

decoded = ""
for letter in encoded:
    decoded += chr(ord(letter) - 2)

print("Decoded message:", decoded)

items = {
    "Laptop": 50000,
    "Mouse": 800,
    "Keyboard": 1500,
    "Headphones": 2000
}

total = 0

print("----- Shopping Bill -----")

for item, price in items.items():
    print(item, ":", price)
    total += price

discount = total * 10 / 100
final_amount = total - discount

print("Total:", total)
print("Discount:", discount)
print("Final amount:", final_amount)

password = "Kavana@123"

if len(password) < 6:
    print("Weak Password")
elif len(password) < 10:
    print("Medium Password")
else:
    print("Strong Password")
    
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70, 80]

common = []

for num in list1:
    if num in list2:
        common.append(num)

print("Common elements:", common)

sentence = "python is easy and python is powerful"

words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:")
for word, count in frequency.items():
    print(word, ":", count)
    
password = "Python@123"

if len(password) >= 8:
    print("Strong length")
else:
    print("Weak password")

if "@" in password or "#" in password:
    print("Contains special character")
else:
    print("No special character")
    

num = 153
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    
num = 5

words = ["Zero", "One", "Two", "Three", "Four",
         "Five", "Six", "Seven", "Eight", "Nine"]

print("Number:", num)
print("In words:", words[num])   
    
a = [10, 20, 30, 40, 50]
b = [30, 40, 60, 70]

common = []

for i in a:
    if i in b:
        common.append(i)

print("Common elements:", common)    

num = 28
total = 0

for i in range(1, num):
    if num % i == 0:
        total += i

if total == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
    
numbers = [10, 20, 30, 40, 50]

rotated = numbers[-2:] + numbers[:-2]

print("Original:", numbers)
print("Rotated:", rotated)    

borrowed_days = 18
free_days = 7
fine_per_day = 5

if borrowed_days > free_days:
    fine = (borrowed_days - free_days) * fine_per_day
    print("Library Fine: ₹", fine)
else:
    print("No Fine")
    
matrix = [
    [2, 4, 6],
    [1, 5, 9],
    [3, 7, 8]
]

total = 0

for i in range(len(matrix)):
    total += matrix[i][i]

print("Diagonal Sum:", total)    

seats = [101, 102, 103, 104, 105]
booked = [102, 104]

for seat in seats:
    if seat not in booked:
        print("Seat", seat, "is available")
    else:
        print("Seat", seat, "is booked")
        
units = 180

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = 100 * 2 + (units - 100) * 4
else:
    bill = 200 * 2 + (units - 200) * 6

print("Units Consumed:", units)
print("Electricity Bill: ₹", bill)

num = 9
square = num ** 2
digit_sum = sum(int(digit) for digit in str(square))

if digit_sum == num:
    print("Neon Number")
else:
    print("Not a Neon Number")
    
text = "programming"

frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

print("Character frequency:", frequency)

most = max(frequency, key=frequency.get)
print("Most frequent character:", most)

num = 153
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
    
student1 = {"name": "Aman", "age": 20}
student2 = {"course": "Python", "year": 2}

student1.update(student2)

print("Merged Dictionary:", student1)    

items = {
    "Book": 120,
    "Pen": 20,
    "Bag": 650,
    "Bottle": 150
}

total = 0

for item, price in items.items():
    print(item, ":", price)
    total += price

discount = total * 0.10
final_amount = total - discount

print("Total:", total)
print("Discount:", discount)
print("Final Bill:", final_amount)

text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("Character Frequency:", frequency)

most_common = max(frequency, key=frequency.get)

print("Most frequent character:", most_common)

items = {
    "Book": 120,
    "Pen": 20,
    "Bag": 650,
    "Bottle": 150
}

total = 0

for item, price in items.items():
    print(item, ":", price)
    total += price

discount = total * 0.10
final_amount = total - discount

print("Total:", total)
print("Discount:", discount)
print("Final Bill:", final_amount)

sentence = "Python programming is interesting"

words = sentence.split()
longest = max(words, key=len)

print("Longest word:", longest)
print("Length:", len(longest))

books = ["Python", "Java", "C Programming"]

borrowed = "Java"

if borrowed in books:
    books.remove(borrowed)
    print(borrowed, "has been borrowed")
else:
    print("Book not available")

print("Available books:", books)

num = 145
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    fact = 1

    for i in range(1, digit + 1):
        fact *= i

    total += fact
    temp //= 10

if total == num:
    print("Strong Number")
else:
    print("Not a Strong Number")
    
numbers = [2, 4, 2, 6, 8, 4, 10]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("Unique elements:", unique)   

numbers = [1, 2, 3, 5, 6]

for i in range(1, 7):
    if i not in numbers:
        print("Missing number:", i)
        
str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")        
    
numbers = [12, 45, 23, 67, 34]

numbers.sort()

print("Second largest:", numbers[-2])

text = "Programming is interesting"
vowels = "aeiou"
count = 0

for ch in text.lower():
    if ch in vowels:
        count += 1

print("Number of vowels:", count)

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70, 80]

common = []

for num in list1:
    if num in list2:
        common.append(num)

print("Common elements:", common)

num = 153
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    
    
sentence = "python is easy and python is powerful"

words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

for word, count in frequency.items():
    print(word, ":", count)    
    
marks = [85, 92, 76, 88, 95, 67, 81]

average = sum(marks) / len(marks)
highest = max(marks)
lowest = min(marks)

print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

passed = sum(1 for mark in marks if mark >= 35)
print("Students Passed:", passed)

def analyze_marks(marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("Total Marks:", total)
    print("Average:", average)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

marks = [85, 90, 76, 88, 95]

analyze_marks(marks)

sentence = "python is easy and python is interesting"

words = sentence.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency:")

for word, count in frequency.items():
    print(word, ":", count)
 
numbers = [12, 45, 23, 67, 34]

numbers = list(set(numbers))
numbers.sort()

print("Second largest number:", numbers[-2])    

    
num = 28
total = 0

for i in range(1, num):
    if num % i == 0:
        total += i

if total == num:
    print("Perfect number")
else:
    print("Not a perfect number")    
    
numbers = [10, 20, 10, 30, 20, 40, 50]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("Original list:", numbers)
print("Without duplicates:", unique)    

num = 153
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    
numbers = [10, 20, 10, 30, 20, 40]
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("Original list:", numbers)
print("Without duplicates:", unique)    

num = 7

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
    
num = 12345
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reversed number:", rev)    