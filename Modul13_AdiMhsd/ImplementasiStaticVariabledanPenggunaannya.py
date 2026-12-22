class Kalkulator:
    # Static variable
    pi = 3.14159

    @staticmethod
    def hitung_luas_lingkaran(jari_jari):
        return Kalkulator.pi * jari_jari ** 2

    @staticmethod
    def hitung_keliling_lingkaran(jari_jari):
        return 2 * Kalkulator.pi * jari_jari

# Penggunaan static variable dan static method
print(f"Nilai pi: {Kalkulator.pi}")
print(f"Luas lingkaran dengan jari-jari 5: {Kalkulator.hitung_luas_lingkaran(5)}")
print(f"Keliling lingkaran dengan jari-jari 5: {Kalkulator.hitung_keliling_lingkaran(5)}")
