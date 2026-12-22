# 1.1 Pengertian String dalam Python
# String adalah urutan karakter yang didefinisikan dalam tanda kutip tunggal atau ganda.
nama = "Python"
versi = '3.9'
print("1.1 String dalam Python:")
print(nama, versi)
print()  # Baris kosong untuk pemisah

# 1.2 Escape Characters
# Escape characters digunakan untuk memasukkan karakter khusus seperti new line (\n) atau tab (\t).
teks = "Hello\nWorld!\tPython's great!"
print("1.2 Escape Characters:")
print(teks)
print()

# 1.3 Operasi `in` Pada String
# Operator `in` digunakan untuk memeriksa apakah substring ada dalam sebuah string.
teks = "Python is amazing"
print("1.3 Operasi `in` Pada String:")
print("Python" in teks)  # Output: True
print("Java" in teks)    # Output: False
print()

# 1.4 Memotong String (String Slicing)
# Slicing adalah teknik untuk mengambil bagian tertentu dari string.
teks = "Manipulasi"
print("1.4 Memotong String:")
print(teks[0:4])  # Output: Mani
print(teks[4:])   # Output: pulasi
print()

# 1.5 Menghitung Panjang String
# Fungsi `len()` digunakan untuk menghitung jumlah karakter dalam string.
teks = "Python"
print("1.5 Menghitung Panjang String:")
print(len(teks))  # Output: 6
print()

# 1.6 Memeriksa Karakter Awal String dengan `startswith()`
# Fungsi ini memeriksa apakah string dimulai dengan karakter tertentu.
teks = "Python Programming"
print("1.6 Memeriksa Karakter Awal String dengan startswith():")
print(teks.startswith("Python"))  # Output: True
print()

# 1.7 Memeriksa Karakter Akhir String dengan `endswith()`
# Fungsi ini memeriksa apakah string berakhir dengan karakter tertentu.
teks = "Python Programming"
print("1.7 Memeriksa Karakter Akhir String dengan endswith():")
print(teks.endswith("Programming"))  # Output: True
print()

# 1.8 Penggabungan String
# Anda dapat menggabungkan beberapa string menggunakan operator `+`.
str1 = "Hello"
str2 = "World"
gabungan = str1 + " " + str2
print("1.8 Penggabungan String:")
print(gabungan)  # Output: Hello World
print()

# 1.9 Perkalian String
# String dapat diulang beberapa kali menggunakan operator `*`.
teks = "Hi! "
print("1.9 Perkalian String:")
print(teks * 3)  # Output: Hi! Hi! Hi!
print()

# 1.10 Format String pada Python
# Format string berguna untuk menggabungkan variabel ke dalam string.

# 1.11 Memformat String dengan Format Specifiers
# Menggunakan format seperti %d, %s untuk memasukkan variabel ke dalam string.
nama = "Alice"
umur = 25
print("1.11 Memformat String dengan Format Specifiers:")
print("Nama saya %s dan umur saya %d" % (nama, umur))
print()

# 1.12 Memformat String dengan Fungsi `format()`
# Menggunakan fungsi `format()` untuk memformat string.
nama = "Alice"
umur = 25
print("1.12 Memformat String dengan Fungsi format():")
print("Nama saya {} dan umur saya {}".format(nama, umur))
print()

# 1.13 Memformat String dengan F-Strings
# Cara modern dan efisien untuk memformat string menggunakan f-strings.
nama = "Alice"
umur = 25
print("1.13 Memformat String dengan F-Strings:")
print(f"Nama saya {nama} dan umur saya {umur}")
print()

# 1.14 Memecah String Menjadi List dan Sebaliknya
# Fungsi `split()` digunakan untuk memecah string menjadi list, sedangkan `join()` menggabungkan list menjadi string.
teks = "Python is fun"
list_kata = teks.split()
print("1.14 Memecah String Menjadi List:")
print(list_kata)  # Output: ['Python', 'is', 'fun']

gabungan = " ".join(list_kata)
print("1.14 Menggabungkan List Menjadi String:")
print(gabungan)  # Output: Python is fun
print()

# 1.15 Mengubah String Menjadi Upper Case
# Fungsi `upper()` mengubah semua huruf dalam string menjadi huruf besar.
teks = "python"
print("1.15 Mengubah String Menjadi Upper Case:")
print(teks.upper())  # Output: PYTHON
print()

# 1.16 Mengubah String Menjadi Lower Case
# Fungsi `lower()` mengubah semua huruf dalam string menjadi huruf kecil.
teks = "PYTHON"
print("1.16 Mengubah String Menjadi Lower Case:")
print(teks.lower())  # Output: python
print()

# 1.17 Mengubah String Menjadi Reverse Case
# Fungsi `swapcase()` mengubah huruf besar menjadi kecil dan sebaliknya.
teks = "Python Is FUN"
print("1.17 Mengubah String Menjadi Reverse Case:")
print(teks.swapcase())  # Output: pYTHON iS fun
print()

# 1.18 Mencari Kata Pada String
# Fungsi `find()` mencari posisi substring pertama yang ditemukan dalam string.
teks = "Python is fun"
posisi = teks.find("is")
print("1.18 Mencari Kata Pada String:")
print(posisi)  # Output: 7
print()

# 1.19 Mereplace Kata Pada String
# Fungsi `replace()` digunakan untuk mengganti substring tertentu dalam string.
teks = "I love Java"
teks_baru = teks.replace("Java", "Python")
print("1.19 Mereplace Kata Pada String:")
print(teks_baru)  # Output: I love Python
print()

# 1.20 Menghapus Karakter Tertentu Pada String
# Fungsi `strip()` menghapus karakter kosong di awal dan akhir string.
teks = "  Hello Python  "
print("1.20 Menghapus Karakter Tertentu Pada String:")
print(teks.strip())   # Output: Hello Python
print(teks.lstrip())  # Output: Hello Python  
print(teks.rstrip())  # Output:   Hello Python
print()

# 1.21 Menghitung Jumlah Karakter Yang Muncul
# Fungsi `count()` menghitung jumlah kemunculan substring dalam string.
teks = "Python is fun"
jumlah_o = teks.count("o")
print("1.21 Menghitung Jumlah Karakter Yang Muncul:")
print(jumlah_o)  # Output: 1
