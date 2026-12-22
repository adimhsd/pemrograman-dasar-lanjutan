# Tutorial Menjalankan Script Python di VS Code

Panduan ini menjelaskan cara paling praktis untuk menjalankan seluruh program praktikum **Pemrograman Dasar Lanjutan** di repositori ini menggunakan **VS Code** dan virtual environment **`.vnv`**.

## Ringkasan Cepat

- Pembuatan `.vnv` dan `pip install -r requirements.txt` **cukup dilakukan sekali saja** di awal (di workspace ini `.vnv` sudah tersedia dan `requests` sudah terpasang).
- Setelah `.vnv` aktif (ditandai awalan **`(.vnv)`** pada baris perintah terminal), kamu cukup mengetik **`python NamaFile.py`** — tidak perlu lagi mengetik `..\.vnv\Scripts\python.exe`.
- Cara paling praktis di VS Code adalah memilih interpreter `.vnv` lalu menekan tombol **▶ (Run Python File)** di pojok kanan atas editor.

---

## 1. Persiapan Awal (Cukup Sekali Saja)

Pastikan **Python 3.12+** sudah terpasang di komputer:

```powershell
python --version
```

Jika kamu baru meng-clone repositori atau folder `.vnv` belum ada, buka terminal di root proyek (`D:\WorkSpace\pemrograman-dasar-lanjutan`) lalu jalankan:

```powershell
python -m venv .vnv
.\.vnv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Untuk **Command Prompt (CMD)**, perintah aktivasinya berbeda:

```cmd
.\.vnv\Scripts\activate.bat
```

Untuk keluar dari virtual environment kapan saja:

```powershell
deactivate
```

> **Jika muncul error `running scripts is disabled on this system` saat menjalankan `Activate.ps1`:**
> Jalankan perintah berikut satu kali di PowerShell, lalu ulangi aktivasi `.vnv`:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

---

## 2. Rekomendasi Extension VS Code

### Wajib / Sangat Disarankan
- **Python** (penerbit: **Microsoft**)
  - Cukup pasang ekstensi **Python** saja; otomatis ikut memasang **Pylance** (autocomplete, pengecekan tipe, navigasi kode) dan **Python Debugger** (debugging dengan breakpoint).

### Opsional
- **Code Runner** (penerbit: **Jun Han**)
  - Tidak wajib karena tombol **▶ Run Python File** dari ekstensi resmi **Python** sudah mencukupi.
  - Jika tetap menggunakan Code Runner, aktifkan pengaturan **`code-runner.runInTerminal`** (`Settings` → cari `run in terminal` → centang **Code-runner: Run In Terminal**). Banyak skrip di proyek ini menggunakan `input()`, yang **tidak bisa** menerima ketikan pengguna di tab *Output*.

---

## 3. Memilih Interpreter `.vnv` di VS Code

1. Buka folder `D:\WorkSpace\pemrograman-dasar-lanjutan` di VS Code.
2. Tekan **`Ctrl + Shift + P`**.
3. Ketik dan pilih **`Python: Select Interpreter`**.
4. Pilih interpreter yang mengarah ke:
   ```text
   .\.vnv\Scripts\python.exe
   ```

Setelah dipilih, VS Code akan otomatis:
- Menggunakan `.vnv` saat menekan tombol **▶ Run Python File**.
- Mengaktifkan `.vnv` secara otomatis setiap kali membuka **Terminal** baru di VS Code (`Ctrl + `` ` ``).

---

## 4. Tiga Cara Menjalankan Script Python

### Cara 1 — Tombol ▶ (Run Python File) *(Paling Praktis)*
1. Buka file `.py` yang ingin dijalankan (misalnya `Modul14_AdiMhsd\TUGAS2.py`).
2. Pastikan di pojok kanan atas sudah memakai interpreter `.vnv`.
3. Klik ikon **▶** (**Run Python File**) di pojok kanan atas editor.
4. Output (dan kolom input jika program meminta `input()`) akan langsung muncul di panel **Terminal**.

### Cara 2 — Terminal VS Code dengan `.vnv` Aktif
1. Buka Terminal VS Code dengan **`Ctrl + `` ` ``**.
2. Pastikan baris prompt diawali **`(.vnv)`**. Jika belum, aktifkan:
   ```powershell
   .\.vnv\Scripts\Activate.ps1
   ```
3. Jalankan skrip langsung dari root workspace:
   ```powershell
   python Modul14_AdiMhsd\TUGAS2.py
   ```
   atau masuk ke folder modul terlebih dahulu:
   ```powershell
   cd Modul14_AdiMhsd
   python TUGAS2.py
   ```
4. Untuk berpindah ke modul lain dari dalam folder modul:
   ```powershell
   cd ..\Modul10_AdiMhsd
   python Tugas_MagicMethod.py
   ```
   atau kembali ke root proyek:
   ```powershell
   cd ..
   ```

### Cara 3 — Tanpa Mengaktifkan `.vnv`
Jika `.vnv` sedang tidak aktif, kamu tetap bisa memanggil interpreter `.vnv` secara langsung:

Dari **root workspace**:
```powershell
.\.vnv\Scripts\python.exe Modul14_AdiMhsd\TUGAS2.py
```

Dari **dalam folder modul**:
```powershell
cd Modul14_AdiMhsd
..\.vnv\Scripts\python.exe TUGAS2.py
```

---

## 5. Catatan Khusus Beberapa Modul

- **File dengan tanda kurung `()` pada nama file** (di `Modul5_AdiMhsd` dan `Modul7_AdiMhsd`, seperti `CastingInt().py`, `CastingPloat().py`, `KonversiList().py`, `MetodeSuper().py`):
  Di PowerShell, **wajib diapit tanda kutip** agar tanda `()` tidak dianggap perintah PowerShell:
  ```powershell
  python "Modul5_AdiMhsd\CastingInt().py"
  python "Modul7_AdiMhsd\MetodeSuper().py"
  ```
- **Modul 4 (`Modul4_AdiMhsd`)**:
  - `main.py`, `AliasingModul.py`, dan `main_package.py` mengimpor modul/paket lokal (`matematika.py` dan `my_package/`). Python otomatis menambahkan direktori file skrip ke `sys.path`, tetapi tetap paling rapi dijalankan dari dalam folder `Modul4_AdiMhsd`.
  - `InstalPaketPIP.py` dan `TestRequest.py` membutuhkan paket **`requests`** (sudah ada di `requirements.txt`) serta **koneksi internet**.
- **Skrip interaktif (`input()`)**:
  Terdapat di Modul 1, 2, 4, 5, 6, 8, 13, dan 14 (contoh: `RegisterApps.py`, `main.py`, `LatihanAccessModifiers.py`, `Tugas.py` Modul 13, `TUGAS2.py` Modul 14). Pastikan dijalankan melalui tab **Terminal**, bukan tab *Output*.
- **Modul 3 & Modul 11 (Operasi File `.txt`)**:
  Seluruh skrip file I/O sudah menggunakan `pathlib.Path(__file__).parent`, jadi aman dijalankan baik dari root workspace maupun dari dalam folder modul.

---

## 6. Troubleshooting Umum

| Masalah | Penyebab | Solusi |
| :--- | :--- | :--- |
| `Activate.ps1 cannot be loaded because running scripts is disabled` | Kebijakan eksekusi skrip PowerShell belum mengizinkan skrip lokal | Jalankan `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` sekali di PowerShell |
| `ModuleNotFoundError: No module named 'requests'` | Skrip dijalankan dengan Python global, bukan `.vnv` | Pilih interpreter `.vnv` di VS Code, aktifkan `.vnv`, dan pastikan sudah menjalankan `pip install -r requirements.txt` |
| Error sintaks/parser PowerShell saat menjalankan file bernama `...().py` | Karakter `()` ditafsirkan sebagai sintaks PowerShell | Apit path file dengan tanda kutip, contoh: `python "Modul5_AdiMhsd\CastingInt().py"` |
| Tidak bisa mengetik saat program meminta `input()` | Skrip berjalan di tab *Output* (mis. lewat Code Runner default) | Jalankan lewat tombol **▶ Run Python File** milik ekstensi resmi Python, atau aktifkan `code-runner.runInTerminal` |
| `ModuleNotFoundError` pada impor lokal di Modul 4 | Eksekusi dari konfigurasi khusus yang mengubah `sys.path` | Jalankan setelah `cd Modul4_AdiMhsd`, lalu `python main.py` atau `python main_package.py` |
