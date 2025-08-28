# to Open a file and read the content of the file.
file = open("input.txt", "r")
data = file.read()
# print(data)
file.close()

#TO modify the content of an existing file to an uppercase.
data = data.upper()

# how to Write to a new file
file = open("input.txt", "w")
file.write("welcome to my first file handling class on Python \n I'm glad to be part of this initiative")
file.close()




# How to handle errors when dealing with files in python

fileName = input("Enter the filename you want to access: ")

try:
    file = open(fileName, "r")
    print(file.read())
    file.close()
except:
    print("Error: File not found or accessed, ensure you type the file name correctly with the extension")

