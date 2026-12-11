from key_generator import generate_key
def encrypt(key):
    secret_key = [3,10,7,12]
    sub = [6,4,3,11,13,12,9,8,2,10,14,15,5,0,7,1]
    data = []
    result = ''

    for i in range(len(key)):
        data.append(int(key[i], 16) ^ secret_key[i % 4])

    for r in range(1024):

        for i in range(1,len(data)):
            data[i] = data[i] ^ data[i-1]
            data[i] = ((data[i] << 1) | (data[i] >> 3)) & 15

        for i in range(len(data)-2, -1, -1):
            data[i] = data[i] ^ data[i+1]
            data[i] = ((data[i] >> 1) | (data[i] << 3)) & 15

    for i in range(len(data)): 
        data[i] = sub[data[i]]

    for i in range(len(data)):
        result += hex(data[i])[2:]

    return result

def decrypt(enc_key):
    secret_key = [3,10,7,12]
    sub = [6,4,3,11,13,12,9,8,2,10,14,15,5,0,7,1]
    data = []
    result = ''

    for i in range(len(enc_key)):
        data.append(int(enc_key[i],16))

    for i in range(len(data)):
        data[i] = sub.index(data[i])

    for r in range(1024):
        for i in range(len(data)-1):
            data[i] = ((data[i] << 1) | (data[i] >> 3)) & 15
            data[i] = data[i] ^ data[i+1]

        for i in range(len(data)-1, 0, -1):
            data[i] = ((data[i] >> 1) | (data[i] << 3)) & 15
            data[i] = data[i] ^ data[i-1]

    for i in range(len(data)):
        data[i] = data[i] ^ secret_key[i % 4]

    for i in range(len(data)):
        result += hex(data[i])[2:]

    return result