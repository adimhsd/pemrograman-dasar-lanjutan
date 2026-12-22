# Membaca seluruh isi file dengan .read()
with open('data.txt', 'r') as file:
    data = file.read()
    print("Di bawah ini adalah Isi file data.txt yang di baca menggunakan metode .read():")
    print(data)

print("\nDi bawah ini adalah Isi file data.txt yang di baca menggunakan metode for")
# Membaca file baris per baris dengan for
with open('data.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() menghapus karakter newline di akhir baris
