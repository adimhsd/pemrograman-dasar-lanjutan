# Meminta input dari pengguna
kalimat = input("Masukkan sebuah kalimat: ")
kata_dicari = input("Masukkan kata yang ingin diganti: ")
kata_pengganti = input("Masukkan kata pengganti: ")

# Mengganti kata dalam kalimat
kalimat_baru = kalimat.replace(kata_dicari, kata_pengganti)
print("Kalimat setelah penggantian:", kalimat_baru)
