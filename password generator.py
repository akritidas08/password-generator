import random
import string

try:
     length=int(input("Enter the length of password: "))
     if length<=0:
         print("Password length should be greater than zero")
     else:
         choice = input("Include symbols? (y/n): ").lower()

         first_characters = string.ascii_letters + string.digits

         if choice == "y":
             all_characters = string.ascii_letters + string.digits + string.punctuation
         else:
             all_characters = string.ascii_letters + string.digits

         password = random.choice(first_characters)

         for i in range(length - 1):
            password += random.choice(all_characters)

         print("Generated Password:", password)
         
except ValueError:
    print("Please enter a valid number.")