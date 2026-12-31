import string
import secrets


while True:
    length = input("How long the password length should be? ")

    if not length.isdecimal():
        print("Please enter a whole number, like 12: ")
    elif int(length)<8 :
        print("Too short. Use at least 8. ")
    else:
        length = int(length)
        break

    
print("Your choice:",length)

letters =string.ascii_letters
numbers = string.digits
symbols =  "@#$%&*!"

all_characters = letters + numbers + symbols

count = int(input("How many password do you want? "))

for number in range(count):
    password = secrets.choice(letters) + secrets.choice(numbers) + secrets.choice(symbols)

    for i in range(length-3):
       password = password + secrets.choice(all_characters)
    characters = list(password)
    secrets.SystemRandom().shuffle(characters)
    password = "".join(characters)


    print(f"password {number+1}: {password}")
   