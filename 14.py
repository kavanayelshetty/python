

word = "banana"

for ch in set(word):
    print(ch, "appears", word.count(ch), "times")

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

balance = 5000

def wallet():
    global balance
    print("1. Check Balance")
    print("2. Add Money")
    print("3. Spend Money")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)
    elif choice == 2:
        amount = int(input("Enter amount: "))
        balance += amount
        print("Money added successfully!")
    elif choice == 3:
        amount = int(input("Enter amount: "))
        if amount <= balance:
            balance -= amount
            print("Payment successful!")
        else:
            print("Insufficient balance")

wallet()

sentence = "python is easy and python is powerful"

words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency:")
for word, count in frequency.items():
    print(word, ":", count)
    
seats = 20

print("Welcome to Movie Booking")
print("Available seats:", seats)

tickets = int(input("Enter number of tickets: "))

if tickets <= seats and tickets > 0:
    seats -= tickets
    print("Booking successful!")
    print("Total price:", tickets * 150)
    print("Remaining seats:", seats)
else:
    print("Seats not available")    