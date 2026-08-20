class Complex:
    def __init__(self, real=0.0, imaginary=0.0):
        self.real = real
        self.imaginary = imaginary

    def add(self, other):
        return Complex(
            self.real + other.real,
            self.imaginary + other.imaginary
        )
    def subtract(self, other):
        return Complex(
            self.real - other.real,
            self.imaginary - other.imaginary
        )
    def __str__(self):
        return f"({self.real}, {self.imaginary})"


c1 = Complex(4.5, 2.3)
c2 = Complex(1.5, 3.7)

print("First Complex Number :", c1)
print("Second Complex Number:", c2)

print("Addition =", c1.add(c2))
print("Subtraction =", c1.subtract(c2))