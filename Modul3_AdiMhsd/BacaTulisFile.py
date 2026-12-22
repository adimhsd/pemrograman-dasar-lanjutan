# import os

# Membuat direktori baru (jika belum ada)
# os.makedirs("data", exist_ok=True)

# Membuat file baru
file_path = "data.txt"
with open(file_path, "w") as file:
    file.write("Hello, world!\n")
    file.write("Ini adalah contoh penulisan ke file.")

# Membaca file
with open(file_path, "r") as file:
    for line in file:
        print(line.strip())

# Menghapus file
# os.remove(file_path)
