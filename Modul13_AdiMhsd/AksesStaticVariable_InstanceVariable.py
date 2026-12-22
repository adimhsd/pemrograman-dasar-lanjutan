class Mahasiswa:
    # Static variable
    jumlah_mahasiswa = 0

    def __init__(self, nama):
        # Instance variable
        self.nama = nama
        Mahasiswa.jumlah_mahasiswa += 1

    def perkenalan(self):
        print(f"Halo, nama saya {self.nama}")

# Membuat instansi
mhs1 = Mahasiswa("Adi Muhamad")
mhs2 = Mahasiswa("Muhamad Debian")

# Mengakses static variable
print(f"Jumlah mahasiswa: {Mahasiswa.jumlah_mahasiswa}")

# Mengakses instance variable
mhs1.perkenalan()
mhs2.perkenalan()
