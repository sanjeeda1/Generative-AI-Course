import os
filename = input('Enter filename: ')
if os.path.exists(filename) and os.path.isfile(filename):
    with open(filename, 'r') as file:
        print(file.read())
else:
    print('File not found. Please check the filename.')
