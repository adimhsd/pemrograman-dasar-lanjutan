# Membuat fungsi untuk menjumlahkan bilangan random
def jumlahkan(*args):
    total = 0
    for angka in args:
        total += angka
    return total

# Contoh pemanggilan fungsi
print(jumlahkan(1, 2, 3, 4, 5))  # Output: 15
print(jumlahkan(10, 20, 30))      # Output: 60
print(jumlahkan(2, 4, 6, 8, 10))  # Output: 30
