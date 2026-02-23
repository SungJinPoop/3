file = open('file.txt', 'r')
print(file.read())
file.close()

file =  open('file.txt', 'r')
print("\n read 1 line")
print(file.readline())
file.close()

file = open('file.txt', 'r')
print("\n read 3 lines")
print(file.readline())
print(file.readline())
print(file.readline())  
file.close()

file = open('file.txt', 'r')
print("\n read all lines in a list using loop")
for line in file:
    print(line)
file.close()