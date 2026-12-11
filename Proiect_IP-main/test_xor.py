from key_generator import generate_key
import os


def xor_bytes(date, cheie):
    rezultat = []
    for i in range(len(date)):
        rezultat.append(date[i] ^ cheie[i % len(cheie)])
    return bytes(rezultat)


def cripteaza_fisier(cale, cheie):
    file = open(cale, 'rb')
    date = file.read()
    file.close()

    file = open(cale + '.enc', 'wb')
    file.write(xor_bytes(date, cheie))
    file.close()

    os.remove(cale)


def decripteaza_fisier(cale, cheie):
    file = open(cale, 'rb')
    date = file.read()
    file.close()
    file = open(cale[:-4], 'wb')
    file.write(xor_bytes(date, cheie))
    file.close()

    os.remove(cale)


def cripteaza_folder(folder, cheie):
    for nume in os.listdir(folder):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale) and not nume.endswith('.enc'):
            cripteaza_fisier(cale, cheie)


def decripteaza_folder(folder, cheie):
    for nume in os.listdir(folder):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale) and nume.endswith('.enc'):
            decripteaza_fisier(cale, cheie)


cheie = bytes.fromhex(open('cheie.txt').read())
cale = 'prosta_folder/secret.txt'
folder = 'prosta_folder'

print("1.inainte :", os.listdir(folder))
cripteaza_folder(folder, cheie)
print("2.dupa criptare:", os.listdir(folder))
decripteaza_folder(folder, cheie)
print("3.dupa decriptare:", os.listdir(folder))
