# Input nama, usia, dan berat badan dari pengguna
nama = input("Masukkan nama: ")
usia_str = input("Masukkan usia: ")
berat_str = input("Masukkan berat badan: ")

# Casting usia ke integer dan berat badan ke float
usia = int(usia_str)
berat = float(berat_str)

# Menyimpan data dalam dictionary
data_pengguna = {
    "nama": nama,
    "usia": usia,
    "berat badan": berat
}

# Menampilkan isi dictionary dalam format yang rapi
print("Data pengguna:")
print("Nama:", data_pengguna["nama"])
print("Usia:", data_pengguna["usia"], "tahun")
print("Berat badan:", data_pengguna["berat badan"], "kg")
