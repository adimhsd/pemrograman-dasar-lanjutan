# Meminta input dari pengguna
kalimat = input("Masukkan sebuah kalimat: ")
karakter = input("Masukkan karakter yang ingin dihitung: ")

# Menghitung jumlah kemunculan karakter
jumlah = kalimat.count(karakter)
print(f"Karakter '{karakter}' muncul {jumlah} kali.")
