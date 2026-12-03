
def ingLyAdding(string):
    if len(string) >= 3:
        if string.endswith("ing"):
            string = string + "ly"
        else:
            string = string + "ing"
    else:
        string = string + "ing"
    print("New string:", string)

string = input("Enter a string: ")
ingLyAdding(string)

