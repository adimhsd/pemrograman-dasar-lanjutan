class Pegawai:
    # Static variable
    jumlah_pegawai = 0
    perusahaan = "PT XYZ"
    def __init__(self, nama, gaji):
        # Instance variables
        self.nama = nama
        self.gaji = gaji
        Pegawai.jumlah_pegawai += 1
    def tampilkan_info(self):
        print(f"Nama: {self.nama}")
        print(f"Gaji: Rp {self.gaji}")
        print(f"Perusahaan: {self.perusahaan}")

# Membuat instansi
pegawai1 = Pegawai("Adi Muhamad", 15000000)
pegawai2 = Pegawai("Muhamad Debian", 12000000)

# Menampilkan informasi
print("Informasi Pegawai 1:")
pegawai1.tampilkan_info()
print("\nInformasi Pegawai 2:")
pegawai2.tampilkan_info()

# Mengubah static variable
Pegawai.perusahaan = "PT ABC"
print("\nSetelah mengubah nama perusahaan:")
pegawai1.tampilkan_info()

# Mengubah instance variable
pegawai1.perusahaan = "PT DEF"
print("\nSetelah mengubah nama perusahaan untuk pegawai1:")
pegawai1.tampilkan_info()
print("\nInformasi Pegawai 2:")
pegawai2.tampilkan_info()
print(f"\nJumlah total pegawai: {Pegawai.jumlah_pegawai}")
