import random

def generate_key():
    key = ''
    chars = 'abcdef0123456789'

    for i in range(64):
        key += random.choice(chars)

    return key

#print(generate_key()) #verificare