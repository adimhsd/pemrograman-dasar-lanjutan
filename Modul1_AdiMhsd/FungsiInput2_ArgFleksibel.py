def jumlahkan(*args):
    total = 0
    for angka in args:
        total += angka
    return total

# Meminta jumlah bilangan yang akan dimasukkan
jumlah_bilangan = int(input("Masukkan jumlah bilangan yang akan dijumlahkan: "))

# Inisialisasi list untuk menyimpan bilangan
bilangan = []

# Meminta pengguna memasukkan bilangan secara berurutan
for i in range(1, jumlah_bilangan + 1):
    bilangan.append(int(input("Masukkan bilangan ke-{} yang akan dijumlahkan: ".format(i))))

# Memanggil fungsi jumlahkan dengan menggunakan *bilangan
hasil_jumlah = jumlahkan(*bilangan)

# Menampilkan hasil jumlah
print("Hasil penjumlahan:", hasil_jumlah)
