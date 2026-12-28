
# Task 4: Read from a File

file = open("student_data.txt", "r")

content = file.read()

print("Reading File Content:")
print("----------------------")
print(content)

file.close()

print("----------------------")
print("File read successfully!")
