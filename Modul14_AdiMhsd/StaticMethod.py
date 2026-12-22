class MathOperations:
    @staticmethod
    def add(x, y):
        return x + y

# Memanggil staticmethod
result = MathOperations.add(5, 3)
print(result)  # Output: 8
