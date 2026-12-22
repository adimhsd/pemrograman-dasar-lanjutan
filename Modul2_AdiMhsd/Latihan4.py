# Meminta input dari pengguna
kalimat = input("Masukkan sebuah kalimat: ")

# Memecah kalimat menjadi list kata
list_kata = kalimat.split()
print("Hasil setelah dipecah ", list_kata)

# Menggabungkan list kata dengan tanda hubung
hasil = "-".join(list_kata)
print("Hasil setelah digabungkan dengan ditambahan tanda '-' :", hasil)
