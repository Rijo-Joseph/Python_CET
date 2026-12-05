class Time:
    def __init__(self, h, m, s):
        self.__hour = h
        self.__minute = m
        self.__second = s

    # Overload + operator
    def __add__(self, t):
        sec = self.__second + t.__second
        minute = self.__minute + t.__minute
        hour = self.__hour + t.__hour

        if sec >= 60:
            minute += sec // 60
            sec = sec % 60

        if minute >= 60:
            hour += minute // 60
            minute = minute % 60

        return Time(hour, minute, sec)

    def display(self):
        print(self.__hour, ":", self.__minute, ":", self.__second)


# Create objects
t1 = Time(2, 45, 50)
t2 = Time(1, 30, 30)

# Add two times
t3 = t1 + t2

print("First Time:")
t1.display()

print("Second Time:")
t2.display()

print("Sum of Time:")
t3.display()