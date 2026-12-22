class A:
    def greet(self):
        print("Hello from A")
class B(A):
    def greet(self):
        print("Hello from B")
class C(A):
    def greet(self):
        print("Hello from C")
class D(B, C):
    pass

obj = D()
obj.greet()
print(D.mro())  # Menampilkan urutan resolusi metode
