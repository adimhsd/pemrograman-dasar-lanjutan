import os

# Menulis ke file baru
with open('output.txt', 'w') as file:
    file.write("Python File Handling\nLearning File Operations in Python")

# Membaca isi file setelah ditulis
with open('output.txt', 'r') as file:
    data = file.read()
    print("Isi file 'output.txt' setelah ditulis:")
    print(data)

# Mengganti nama file dari 'output.txt' menjadi 'new_output.txt'
os.rename('output.txt', 'new_output.txt')
print("\nFile berhasil diganti nama menjadi 'new_output.txt'.")

# Menghapus file 'new_output.txt'
os.remove('new_output.txt')
print("\nFile 'new_output.txt' berhasil dihapus.")
