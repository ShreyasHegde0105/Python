#Cryptography Challenge #1 - www.101computing.net/cryptography-challenge-1/
import random, time

#A basic encryption algorithm...
def encrypt(plaintext, key):
  alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
  ciphertext = ""
  for i in range(0,len(plaintext)):
    character = plaintext[i]
    ciphertext = ciphertext + character
    for j in range (0,key):
      ciphertext = ciphertext + random.choice(alphabet)
  return ciphertext

def decrypt(ciphertext, key):
   plaintext = ""
   step = 1 + key
   for i in range(0, len(ciphertext),step):
      plaintext = plaintext + ciphertext[i]
   return plaintext
      
while True:
   print("\nHey, I think you want to play with a Caesar Cipher!")
   print("What would you like to do?")
   print("1. Encrypt")
   print("2. Decrypt")
   print("3. Exit")

   choice = input("Enter your choice (1/2/3): ").strip()
   if choice == '1':
      plaintext = input("Enter the plain text:")
      key = int(input("Enter the key:"))
      ciphertext = encrypt(plaintext, key)
      print("Cipher Text: ", ciphertext)
   elif choice == '2' :
      ciphertext = input("Enter the Cipher Text:")
      key = int(input("Enter the key: "))
      plaintext = decrypt(ciphertext, key)
      print("Plain Text :", plaintext)
   elif choice == '3':
      print("Exiting...")
      break
   else:
      print("Invalid choice!")
      