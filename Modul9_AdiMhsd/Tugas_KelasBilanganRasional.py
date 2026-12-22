def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

class Rational:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")
        self.numerator = numerator
        self.denominator = denominator
        self.simplify()

    def simplify(self):
        common_divisor = gcd(self.numerator, self.denominator)
        self.numerator //= common_divisor
        self.denominator //= common_divisor

    def __add__(self, other):
        new_numerator = self.numerator * other.denominator + other.numerator * self.denominator
        new_denominator = self.denominator * other.denominator
        return Rational(new_numerator, new_denominator)

    def __sub__(self, other):
        new_numerator = self.numerator * other.denominator - other.numerator * self.denominator
        new_denominator = self.denominator * other.denominator
        return Rational(new_numerator, new_denominator)

    def __mul__(self, other):
        new_numerator = self.numerator * other.numerator
        new_denominator = self.denominator * other.denominator
        return Rational(new_numerator, new_denominator)

    def __truediv__(self, other):
        if other.numerator == 0:
            raise ValueError("Cannot divide by zero.")
        new_numerator = self.numerator * other.denominator
        new_denominator = self.denominator * other.numerator
        return Rational(new_numerator, new_denominator)

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

# Membuat objek Rational
r1 = Rational(1, 2)  # 1/2
r2 = Rational(3, 4)  # 3/4

# Operasi antar bilangan rasional
r3 = r1 + r2
r4 = r1 - r2
r5 = r1 * r2
r6 = r1 / r2

print(r3)  # Output: 5/4
print(r4)  # Output: -1/4
print(r5)  # Output: 3/8
print(r6)  # Output: 2/3
