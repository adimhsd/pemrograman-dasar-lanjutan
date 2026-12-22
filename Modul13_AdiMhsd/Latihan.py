class Buku:
    jumlah_buku = 0
    total_harga = 0

    def __init__(self, judul, penulis, harga):
        self.judul = judul
        self.penulis = penulis
        self.harga = harga
        Buku.jumlah_buku += 1
        Buku.total_harga += harga

    def tampilkan_info(self):
        print(f"Judul: {self.judul}")
        print(f"Penulis: {self.penulis}")
        print(f"Harga: Rp {self.harga}")

    @staticmethod
    def hitung_rata_rata():
        if Buku.jumlah_buku > 0:
            rata_rata = Buku.total_harga / Buku.jumlah_buku
            print(f"Rata-rata harga buku: Rp {rata_rata:.2f}")
        else:
            print("Belum ada buku yang ditambahkan.")

# Fungsi untuk input data buku
def input_buku():
    judul = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")
    harga = float(input("Masukkan harga buku: "))
    return Buku(judul, penulis, harga)

# Penggunaan kelas Buku dengan input dari pengguna
while True:
    print("\nMenu:")
    print("1. Tambah buku")
    print("2. Tampilkan statistik")
    print("3. Keluar")
    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 1:
        buku_baru = input_buku()
        print("Buku baru berhasil ditambahkan!")
    elif pilihan == 2:
        print("\nStatistik Buku:")
        print(f"Jumlah buku: {Buku.jumlah_buku}")
        Buku.hitung_rata_rata()
    elif pilihan == 3:
        break
    else:
        print("Pilihan tidak valid.")
