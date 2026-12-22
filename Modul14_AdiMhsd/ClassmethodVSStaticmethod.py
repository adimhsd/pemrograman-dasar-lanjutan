class Example:
    value = 10
    @classmethod
    def class_method(cls):
        return f"Class value: {cls.value}"
    @staticmethod
    def static_method():
        return "This is a static method"

# Penggunaan
print(Example.class_method())  # Output: Class value: 10
print(Example.static_method())  # Output: This is a static method
