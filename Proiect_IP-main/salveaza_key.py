from key_generator import generate_key

file = open('cheie.txt', 'w')
file.write(generate_key())
file.close()
