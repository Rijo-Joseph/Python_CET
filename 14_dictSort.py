
my_dict = {'b': 20, 'a': 10, 'd': 40, 'c': 30}

ascending = dict(sorted(my_dict.items()))

descending = dict(sorted(my_dict.items(), reverse=True))

print("Original Dictionary:", my_dict)
print("Ascending Order:", ascending)
print("Descending Order:", descending)
