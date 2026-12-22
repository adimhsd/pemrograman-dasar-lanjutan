# Variabel global
global_var = "Ini adalah variabel global"

def fungsi():
    # Variabel lokal
    local_var = "Ini adalah variabel lokal"
    print(local_var)  # Mencetak variabel lokal

    # Jika kita mencoba mencetak variabel global di dalam fungsi
    # yang juga memiliki variabel lokal dengan nama yang sama
    # maka yang diakses adalah variabel lokal
    print(global_var)  # Mencetak variabel global

# Memanggil fungsi
fungsi()

# Jika kita mencoba mengakses variabel lokal di luar fungsi,
# akan menghasilkan error karena variabel lokal hanya berlaku
# di dalam fungsi tempat mereka didefinisikan
# print(local_var)  # Ini akan menghasilkan error
