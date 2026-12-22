class FileManager:
    def __init__(self, file_name):
        self.file_name = file_name
        self.file = open(file_name, 'w')
        print(f"File {self.file_name} dibuka.")
    def write_data(self, data):
        self.file.write(data)
    def __del__(self):
        self.file.close()
        print(f"File {self.file_name} ditutup.")
        
# Menggunakan FileManager
file_mgr = FileManager("contoh.txt")
file_mgr.write_data("Ini adalah contoh data.\n")
# Ketika file_mgr dihapus, destructor akan menutup file
del file_mgr
