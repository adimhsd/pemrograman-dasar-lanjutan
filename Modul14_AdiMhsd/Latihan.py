import math

class GeometryCalculator:
    calculation_count = 0

    @staticmethod
    def circle_area(radius):
        GeometryCalculator.calculation_count += 1
        return math.pi * radius ** 2

    @staticmethod
    def circle_circumference(radius):
        GeometryCalculator.calculation_count += 1
        return 2 * math.pi * radius

    @staticmethod
    def rectangle_area(length, width):
        GeometryCalculator.calculation_count += 1
        return length * width

    @staticmethod
    def rectangle_perimeter(length, width):
        GeometryCalculator.calculation_count += 1
        return 2 * (length + width)

    @classmethod
    def get_calculation_count(cls):
        return cls.calculation_count

    @classmethod
    def reset_calculation_count(cls):
        cls.calculation_count = 0

# Penggunaan dengan input()
radius = float(input("Masukkan jari-jari lingkaran: "))
length = float(input("Masukkan panjang persegi panjang: "))
width = float(input("Masukkan lebar persegi panjang: "))

print(GeometryCalculator.circle_area(radius))
print(GeometryCalculator.circle_circumference(radius))
print(GeometryCalculator.rectangle_area(length, width))
print(GeometryCalculator.rectangle_perimeter(length, width))
print(f"Total calculations: {GeometryCalculator.get_calculation_count()}")

GeometryCalculator.reset_calculation_count()
print(f"After reset: {GeometryCalculator.get_calculation_count()}")
