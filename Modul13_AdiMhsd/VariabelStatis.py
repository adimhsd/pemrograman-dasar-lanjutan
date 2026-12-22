class Mobil:
    jumlah_roda = 4  # Variabel statis
    def __init__(self, merek):
        self.merek = merek  # Variabel instance

mobil1 = Mobil("Toyota")
mobil2 = Mobil("Honda")

print(mobil1.jumlah_roda)  # Output: 4
print(mobil2.jumlah_roda)  # Output: 4
