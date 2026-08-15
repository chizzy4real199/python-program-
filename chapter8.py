class Polynomial:

    def __init__(self, terms=None):
        if terms is None:
            self.terms = {}
        else:
            self.terms = terms

    # Access coefficient
    def __getitem__(self, exponent):
        return self.terms.get(exponent, 0)

    # Set coefficient
    def __setitem__(self, exponent, coefficient):
        self.terms[exponent] = coefficient

    # Highest exponent
    def __len__(self):
        if not self.terms:
            return 0
        return max(self.terms.keys())

    # String representation
    def __str__(self):
        if not self.terms:
            return "0"

        expression = []

        for exp in sorted(self.terms.keys(), reverse=True):
            coeff = self.terms[exp]

            if coeff == 0:
                continue
            elif exp == 0:
                expression.append(f"{coeff}")
            elif exp == 1:
                expression.append(f"{coeff}x")
            else:
                expression.append(f"{coeff}x^{exp}")

        return " + ".join(expression)

    # Addition
    def __add__(self, other):
        result = Polynomial(self.terms.copy())

        for exp, coeff in other.terms.items():
            result[exp] = result[exp] + coeff

        return result

    # Subtraction
    def __sub__(self, other):
        result = Polynomial(self.terms.copy())

        for exp, coeff in other.terms.items():
            result[exp] = result[exp] - coeff

        return result


# Driver Program
p1 = Polynomial({2:3, 1:2, 0:5})
p2 = Polynomial({3:1, 2:4, 0:7})

print("P1 =", p1)
print("P2 =", p2)

print("Coefficient of x² in P1 =", p1[2])
print("Highest exponent =", len(p1))

print("P1 + P2 =", p1 + p2)
print("P1 - P2 =", p1 - p2)