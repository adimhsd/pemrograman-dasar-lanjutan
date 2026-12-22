class PengelolaFile:
    def __init__(self, nama_file):
        self.nama_file = nama_file
        self.file = open(nama_file, 'w')
        print(f"File {self.nama_file} dibuka untuk penulisan.")

    def tulis_data(self, data):
        self.file.write(data)
        print(f"Data '{data}' ditulis ke dalam file {self.nama_file}.")

    def __del__(self):
        self.file.close()
        print(f"File {self.nama_file} telah ditutup.")

# Membuat objek PengelolaFile
file_pengelola = PengelolaFile("output.txt")
file_pengelola.tulis_data("Adi Muhamad adalah Penulis data/file Ini.")

# Menghapus objek untuk menutup file
del file_pengelola
