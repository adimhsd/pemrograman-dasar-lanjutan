# Input panjang dan lebar sebagai string
panjang_str = input("Masukkan panjang: ")
lebar_str = input("Masukkan lebar: ")

# Casting input dari string ke float
panjang = float(panjang_str)
lebar = float(lebar_str)

# Menghitung luas persegi panjang
luas = panjang * lebar

# Menampilkan hasil dengan casting float ke string
print("Luas persegi panjang: " + str(luas))
