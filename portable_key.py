import os
import psutil
from key_generator import generate_key

def detect_usb():
    usb = psutil.disk_partitions()

    for i in range(len(usb)):
        if 'removable' in usb[i].opts:
            return usb[i].device

def find_key():
    usb = detect_usb()
    file = os.listdir(usb)
    
    if 'key.txt' in file:
        return True

    return None

def write_key():
    usb = detect_usb()
    if usb != None and find_key() != True:
        key = generate_key()
        path = os.path.join(usb,'key.txt')
        file = open(path, 'w')
        file.write(key)
        file.close()
        return key

    return None

def read_key():
   usb = detect_usb()
   if usb != None and find_key() == True:
        path = os.path.join(usb,'key.txt')
        file = open(path,'r')
        key = file.read()
        file.close()
        return key

   return None