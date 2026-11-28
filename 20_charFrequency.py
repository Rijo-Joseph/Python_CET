
string = input("Enter a string: ")

ch = input("Enter the character to count: ")

count = 0

for i in string:
    if i == ch:
        count = count + 1

print("Frequency of", ch, "=", count)
