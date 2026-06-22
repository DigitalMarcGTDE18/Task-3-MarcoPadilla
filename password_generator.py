import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
           'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D',
           'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
            'S' , 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

# Easy version for creating a password
#for letter in range(nr_letters):
 #   print(f'{letters[letter]}', end='')
#for symbol in range(nr_symbols):
 #   print(f'{symbols[symbol]}', end='')
#for number in range(nr_numbers):
 #   print(f'{numbers[number]}', end='')

password_list = []

for letter in range(nr_letters):
   random_index = random.randint(0, len(letters) - 1)
   password_list.append(letters[random_index])
for symbol in range(nr_symbols):
   random_index = random.randint(0, len(symbols) - 1)
   password_list.append(symbols[random_index])
for number in range(nr_numbers):
    random_index = random.randint(0, len(numbers) - 1)
    password_list.append(numbers[random_index])

random.shuffle(password_list)

for char in password_list:
    print(char, end="")







