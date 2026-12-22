def jumlahkan(*args):
    total = 0
    for angka in args:
        total += angka
    return total

# Meminta input dari pengguna
input_bilangan = input("Masukkan bilangan yang akan dijumlahkan (pisahkan dengan spasi): ")

# Membagi input menjadi daftar bilangan
bilangan = [int(x) for x in input_bilangan.split()]

# Memanggil fungsi jumlahkan dengan menggunakan *bilangan
hasil_jumlah = jumlahkan(*bilangan)

# Menampilkan hasil jumlah
print("Hasil penjumlahan:", hasil_jumlah)
