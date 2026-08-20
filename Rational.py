from math import gcd

class RationalNumber:
    def __init__(self, numerator=0, denominator=1):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")

        common = gcd(numerator, denominator)

        self.numerator = numerator // common
        self.denominator = denominator // common

        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1

    def add(self, other):
        num = self.numerator * other.denominator + other.numerator * self.denominator
        den = self.denominator * other.denominator
        return RationalNumber(num, den)

    def subtract(self, other):
        num = self.numerator * other.denominator - other.numerator * self.denominator
        den = self.denominator * other.denominator
        return RationalNumber(num, den)

    def multiply(self, other):
        num = self.numerator * other.numerator
        den = self.denominator * other.denominator
        return RationalNumber(num, den)

    def divide(self, other):
        num = self.numerator * other.denominator
        den = self.denominator * other.numerator
        return RationalNumber(num, den)

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def to_float(self):
        return self.numerator / self.denominator


r1 = RationalNumber(2, 4)
r2 = RationalNumber(3, 5)

print("First Rational Number :", r1)
print("Second Rational Number:", r2)

print("Addition =", r1.add(r2))
print("Subtraction =", r1.subtract(r2))
print("Multiplication =", r1.multiply(r2))
print("Division =", r1.divide(r2))

print("\nFloating Point Values")
print("r1 =", r1.to_float())
print("r2 =", r2.to_float())