import os
import psutil

def main_dir():
    while True:
        os.system('cls')
        driver = psutil.disk_partitions()

        for i in range(len(driver)):
            print(i,driver[i].device)

        option = int(input("Select option: "))
        if 0 <= option < len(driver):
            path = driver[option].device
            open_folder(path)
        else: print("\033[1;91m!INVALID_SELECTION!\033[0m")

def open_folder(path):
    while True:
        os.system('cls')
        print(path)

        folder = os.listdir(path)
        if len(folder) == 0: print('\033[1;91mFolder Empty\033[0m')
                    

        for i in range(len(folder)):
            print(i,folder[i])

        print(len(folder),'\033[1;91m!GO_BACK!\033[0m')
        print(len(folder)+1,'\033[1;91m!GO_TO_DIRECTORIES!\033[0m')
        option = int(input("Select option: "))

        if 0 <= option < len(folder):
            if os.path.isdir(os.path.join(path,folder[option])):
                new_path = os.path.join(path, folder[option])
                path = new_path
            elif os.path.isfile(os.path.join(path,folder[option])):
                new_path = os.path.join(path, folder[option])
                open_file(new_path)

        if option == len(folder):
            path = go_back(path)
        if option == len(folder)+1:
            return            
    

def open_file(path):
    return os.startfile(path)

def go_back(path):
    return os.path.dirname(path)

while True:
    main_dir()