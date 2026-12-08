from key_generator import generate_key
def encrypt(key):
    secret_key = [3, 10, 7, 12]
    data = []

    for i in range(len(key)):
        data.append(int(key[i], 16) ^ secret_key[i % 4])

    for r in range(1024):

        # Stanga -> Dreapta
        for i in range(1, len(data)):
            data[i] = data[i] ^ data[i-1]
            data[i] = ((data[i] << 1) | (data[i] >> 3)) & 15

        # Dreapta -> Stanga
        for i in range(len(data)-2, -1, -1):
            data[i] = data[i] ^ data[i+1]
            data[i] = ((data[i] >> 1) | (data[i] << 3)) & 15

    print(data)

encrypt(generate_key())