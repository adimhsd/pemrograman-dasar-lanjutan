class Mobil:
    jumlah_roda = 4  # Variabel statis
    def __init__(self, merek):
        self.merek = merek  # Variabel instance

mobil1 = Mobil("Toyota")
mobil2 = Mobil("Honda")
mobil1.warna = "Merah"
mobil2.warna = "Hitam"
print(mobil1.warna)  # Output: Merah
print(mobil2.warna)  # Output: Hitam
