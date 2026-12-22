# Meminta input dari pengguna
teks = input("Masukkan sebuah string: ")

# Memeriksa apakah string dimulai dengan huruf besar
if teks.startswith(teks[0].upper()):
    print("Apakah string dimulai dengan huruf besar? Ya")
else:
    print("Apakah string dimulai dengan huruf besar? Tidak")

# Memeriksa apakah string mengandung kata 'Python'
if "Python" in teks:
    print("Apakah string mengandung kata 'Python'? Ya")
else:
    print("Apakah string mengandung kata 'Python'? Tidak")
