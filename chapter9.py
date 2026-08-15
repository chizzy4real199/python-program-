class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year


class Employee:
    def __init__(self, name, salary, birthday, departmentCode):
        self.name = name
        self.salary = salary
        self.birthday = birthday
        self.departmentCode = departmentCode

    def monthly_pay(self, current_month):
        pay = self.salary
        if self.birthday.month == current_month:
            pay += 100
        return pay


emp1 = Employee("John", 2500, Date(15, 7, 1998), 101)
emp2 = Employee("Mary", 3200, Date(20, 12, 1995), 102)

print("John's Pay =", emp1.monthly_pay(7))
print("Mary's Pay =", emp2.monthly_pay(7))