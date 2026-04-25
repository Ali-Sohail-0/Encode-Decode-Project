import random
import string

def generate_prefix():
    return ''.join(random.choices(string.ascii_lowercase, k=3))

def encode(message):
    if len(message) < 3:
        return message[::-1]

    prefix = generate_prefix()
    encoded = message[1:] + message[0]
    return prefix + encoded + prefix

def decode(message):
    if len(message) < 3:
        return message[::-1]
    
    core = message[3:-3]
    decoded = core[-1] + core[:-1]
    return decoded

while True:
    choice = input("Encode or Decode: ").lower()
    text = input("Enter message: ")

    if choice == "encode":
        print("Encoded:", encode(text))
    elif choice == "decode":
        print("Decoded:", decode(text))
    else:
        print("Invalid choice")

    reuse = input("Continue? (yes/no): ").lower()
    if reuse != 'yes':
        break
