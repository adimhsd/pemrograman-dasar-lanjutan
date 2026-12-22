class Example:
    def instance_method(self, x):
        return f"Instance method called with {x}"
    
    @staticmethod
    def static_method(x):
        return f"Static method called with {x}"

# Penggunaan instance method
obj = Example()
print(obj.instance_method(5))  # Output: Instance method called with 5

# Penggunaan static method
print(Example.static_method(5))  # Output: Static method called with 5
