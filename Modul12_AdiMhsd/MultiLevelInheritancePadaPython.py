class A:
    def method_a(self):
        print("Ini adalah method dari kelas A")

class B(A):
    def method_b(self):
        print("Ini adalah method dari kelas B")

class C(B):
    def method_c(self):
        print("Ini adalah method dari kelas C")

obj = C()
obj.method_a()  # Mewarisi dari A
obj.method_b()  # Mewarisi dari B
obj.method_c()  # Milik C
