class Perusahaan:
    nama = "PT Maju Bersama"
    jumlah_karyawan = 0
    total_gaji = 0

    @classmethod
    def tambah_karyawan(cls, karyawan):
        cls.jumlah_karyawan += 1
        cls.total_gaji += karyawan.gaji

    @classmethod
    def tampilkan_info_perusahaan(cls):
        print(f"Nama Perusahaan: {cls.nama}")
        print(f"Jumlah Karyawan: {cls.jumlah_karyawan}")
        print(f"Total Gaji: Rp {cls.total_gaji:,}")
        if cls.jumlah_karyawan > 0:
            print(f"Rata-rata Gaji: Rp {cls.total_gaji / cls.jumlah_karyawan:,.2f}")

class Karyawan:
    id_terakhir = 0

    def __init__(self, nama, posisi, gaji):
        Karyawan.id_terakhir += 1
        self.id = Karyawan.id_terakhir
        self.nama = nama
        self.posisi = posisi
        self.gaji = gaji
        Perusahaan.tambah_karyawan(self)

    def tampilkan_info(self):
        print(f"ID: {self.id}")
        print(f"Nama: {self.nama}")
        print(f"Posisi: {self.posisi}")
        print(f"Gaji: Rp {self.gaji:,}")

    def naikkan_gaji(self, persentase):
        kenaikan = self.gaji * (persentase / 100)
        Perusahaan.total_gaji += kenaikan
        self.gaji += kenaikan
        print(f"Gaji {self.nama} dinaikkan {persentase}%")
        print(f"Gaji baru: Rp {self.gaji:,}")

# Fungsi untuk input data karyawan
def input_karyawan():
    nama = input("Masukkan nama karyawan: ")
    posisi = input("Masukkan posisi karyawan: ")
    gaji = float(input("Masukkan gaji karyawan: "))
    return Karyawan(nama, posisi, gaji)

# Inisialisasi daftar karyawan
daftar_karyawan = []

# Penggunaan sistem manajemen karyawan
while True:
    print("\nMenu:")
    print("1. Tambah karyawan")
    print("2. Tampilkan informasi perusahaan")
    print("3. Tampilkan informasi semua karyawan")
    print("4. Naikkan gaji karyawan")
    print("5. Keluar")
    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 1:
        karyawan_baru = input_karyawan()
        daftar_karyawan.append(karyawan_baru)
        print("Karyawan baru berhasil ditambahkan!")
    elif pilihan == 2:
        Perusahaan.tampilkan_info_perusahaan()
    elif pilihan == 3:
        print("Informasi Semua Karyawan:")
        for karyawan in daftar_karyawan:
            karyawan.tampilkan_info()
            print()
    elif pilihan == 4:
        id_karyawan = int(input("Masukkan ID karyawan yang ingin dinaikkan gajinya: "))
        persentase = float(input("Masukkan persentase kenaikan gaji: "))
        # Cari karyawan berdasarkan ID
        karyawan_ditemukan = None
        for karyawan in daftar_karyawan:
            if karyawan.id == id_karyawan:
                karyawan_ditemukan = karyawan
                break
        if karyawan_ditemukan:
            karyawan_ditemukan.naikkan_gaji(persentase)
        else:
            print("Karyawan dengan ID tersebut tidak ditemukan.")
    elif pilihan == 5:
        break
    else:
        print("Pilihan tidak valid.")
