# Python tidak mendukung metode dengan nama yang sama tetapi parameter berbeda
class Example:
    def add(self, a, b):
        return a + b

    # Ini akan menggantikan metode sebelumnya
    def add(self, a, b, c):
        return a + b + c

obj = Example()
# obj.add(2, 3)  # Error, karena metode pertama sudah ditimpa oleh metode kedua
