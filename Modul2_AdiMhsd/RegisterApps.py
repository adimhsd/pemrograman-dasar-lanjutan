# Aplikasi pendaftaran pengguna
def register_user():
    # Input pengguna
    first_name = input("Masukkan nama depan Anda: ").strip()
    last_name = input("Masukkan nama belakang Anda: ").strip()
    password = input("Buat password: ").strip()
    # Validasi panjang password
    if len(password) < 8:
        print("Password terlalu pendek, harus minimal 8 karakter.")
        return
    # Membuat full name dengan menggabungkan nama depan dan belakang
    full_name = first_name + " " + last_name
    # Format output menggunakan f-string
    print(f"Pendaftaran berhasil, {full_name.upper()}!")
    print(f"Password Anda ({len(password)} karakter) telah tersimpan dengan aman.")
    # Contoh perbandingan string untuk memberikan akses khusus
    user_role = input("Masukkan peran Anda (user/admin): ").lower()
    if user_role == "admin":
        print(f"Selamat datang {full_name}, Anda memiliki akses admin.")
    else:
        print(f"Selamat datang {full_name}, Anda memiliki akses pengguna umum.")
# Menjalankan aplikasi
register_user()
