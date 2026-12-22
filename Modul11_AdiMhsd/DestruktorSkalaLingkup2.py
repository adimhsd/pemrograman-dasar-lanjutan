class Contoh:
    def __init__(self, nama):
        self.nama = nama
def buat_objek():
    obj = Contoh("Objek2")
    print("Fungsi selesai.")
    return obj

# Memanggil fungsi dan menyimpan objek yang dikembalikan
objek_baru = buat_objek()
print(objek_baru.nama)  # Output: Objek2
