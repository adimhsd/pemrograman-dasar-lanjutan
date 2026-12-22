class A:
    def show(self):
        print("Ini adalah kelas A")
class B:
    def display(self):
        print("Ini adalah kelas B")
class C(A, B):
    pass

obj = C()
obj.show()      # Mewarisi dari A
obj.display()   # Mewarisi dari B
