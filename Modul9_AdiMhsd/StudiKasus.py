class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag
    def __add__(self, other):
        real_part = self.real + other.real
        imag_part = self.imag + other.imag
        return ComplexNumber(real_part, imag_part)
    def __sub__(self, other):
        real_part = self.real - other.real
        imag_part = self.imag - other.imag
        return ComplexNumber(real_part, imag_part)
    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.imag * other.real + self.real * other.imag
        return ComplexNumber(real_part, imag_part)
    def __str__(self):
        return f"({self.real} + {self.imag}i)"

# Membuat objek ComplexNumber
c1 = ComplexNumber(3, 2)
c2 = ComplexNumber(1, 7)
# Operasi antara dua bilangan kompleks
c3 = c1 + c2
c4 = c1 - c2
c5 = c1 * c2
print(c3)  # Output: (4 + 9i)
print(c4)  # Output: (2 - 5i)
print(c5)  # Output: (-11 + 23i)
