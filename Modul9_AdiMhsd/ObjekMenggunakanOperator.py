class Matrix:
    def __init__(self, value):
        self.value = value
    def __mul__(self, other):
        return Matrix(self.value * other.value)
    def __truediv__(self, other):
        if other.value != 0:
            return Matrix(self.value / other.value)
        else:
            raise ValueError("Cannot divide by zero!")
    def __str__(self):
        return f"Matrix({self.value})"

# Membuat objek Matrix
m1 = Matrix(10)
m2 = Matrix(5)
# Perkalian dan pembagian objek Matrix
m3 = m1 * m2
m4 = m1 / m2
print(m3)  # Output: Matrix(50)
print(m4)  # Output: Matrix(2.0)
