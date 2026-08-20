class Time:
    def __init__(self, hour=0, minute=0, second=0):
        self.hour = hour
        self.minute = minute
        self.second = second

    def tick(self):
        self.second += 1

        if self.second == 60:
            self.second = 0
            self.minute += 1

        if self.minute == 60:
            self.minute = 0
            self.hour += 1

        if self.hour == 24:
            self.hour = 0

    def __str__(self):
        return f"{self.hour:02}:{self.minute:02}:{self.second:02}"


print("Increment into next minute")
t1 = Time(10, 59, 59)
print("Before:", t1)
t1.tick()
print("After :", t1)

print("\nIncrement into next hour")
t2 = Time(11, 59, 59)
print("Before:", t2)
t2.tick()
print("After :", t2)

print("\nIncrement into next day")
t3 = Time(23, 59, 59)
print("Before:", t3)
t3.tick()
print("After :", t3)