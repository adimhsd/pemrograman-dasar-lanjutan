# Praktikum Pemrograman Dasar Lanjutan (Python)

Repositori ini berisi kumpulan kode program materi, latihan, studi kasus, dan tugas praktikum **Pemrograman Dasar Lanjutan** menggunakan bahasa pemrograman **Python**, yang disusun secara bertahap mulai dari **Modul 1** hingga **Modul 14** (oleh **Adi Muhamad / `AdiMhsd`**).

## Ringkasan Modul

| Modul | Direktori | Topik Utama | Studi Kasus / Tugas Utama |
| :--- | :--- | :--- | :--- |
| Modul 1 | [Modul1_AdiMhsd](./Modul1_AdiMhsd) | Fungsi & Ruang Lingkup Variabel | Penjumlahan dinamis dengan `*args`, global vs lokal |
| Modul 2 | [Modul2_AdiMhsd](./Modul2_AdiMhsd) | Manipulasi String | Latihan interaktif (`Latihan1.py`–`Latihan6.py`), `RegisterApps.py` |
| Modul 3 | [Modul3_AdiMhsd](./Modul3_AdiMhsd) | File Handling | Operasi baca/tulis/ubah nama/hapus file (`Latihan.py`, `Tugas.py`) |
| Modul 4 | [Modul4_AdiMhsd](./Modul4_AdiMhsd) | Modul, Paket, & PIP | Kalkulator modular (`matematika.py`, `main.py`), `my_package`, `requests` |
| Modul 5 | [Modul5_AdiMhsd](./Modul5_AdiMhsd) | Tipe Data & Type Casting | Konversi primitif & koleksi, penanganan `ValueError`, latihan casting |
| Modul 6 | [Modul6_AdiMhsd](./Modul6_AdiMhsd) | Paradigma Pemrograman & Pengenalan OOP | Perbandingan prosedural/fungsional/OOP, `ProgramManajemenKaryawan.py` |
| Modul 7 | [Modul7_AdiMhsd](./Modul7_AdiMhsd) | Inheritance & Method Overriding | `TokoOnlineInheritance.py`, `TugasInheritance.py`, `TugasBankAccountOverriding.py` |
| Modul 8 | [Modul8_AdiMhsd](./Modul8_AdiMhsd) | Enkapsulasi, Access Modifiers, & Property Decorators | `BankAccount` interaktif, validasi telepon `Pengguna`, `Student` & `GraduateStudent` |
| Modul 9 | [Modul9_AdiMhsd](./Modul9_AdiMhsd) | Operator Overloading | `Vector3D`, `ComplexNumber`, `Rational` (dengan penyederhanaan GCD) |
| Modul 10 | [Modul10_AdiMhsd](./Modul10_AdiMhsd) | Magic Methods (Dunder Methods) | `Vector`, `Rectangle`, dan `Time` (`HH:MM:SS`) |
| Modul 11 | [Modul11_AdiMhsd](./Modul11_AdiMhsd) | Destruktor (`__del__`) & Siklus Hidup Objek | `KoneksiDatabase`, `FileManager`, `PengelolaFile` |
| Modul 12 | [Modul12_AdiMhsd](./Modul12_AdiMhsd) | Multiple Inheritance, Multi-level Inheritance, & MRO | `Penguin`, `Application` (`Logger` + `Authenticator`), `Smartphone` |
| Modul 13 | [Modul13_AdiMhsd](./Modul13_AdiMhsd) | Static Variable & Instance Variable | `Kalkulator`, statistik `Buku` interaktif, manajemen `Perusahaan` & `Karyawan` |
| Modul 14 | [Modul14_AdiMhsd](./Modul14_AdiMhsd) | `@classmethod` & `@staticmethod` | `DateUtils`, `GeometryCalculator`, `AppConfig`, sistem perpustakaan `Library` |

## Struktur Direktori

```text
pemrograman-dasar-lanjutan/
├── Modul1_AdiMhsd/      # Fungsi, parameter, return, *args, ruang lingkup variabel
├── Modul2_AdiMhsd/      # Manipulasi string & aplikasi registrasi sederhana
├── Modul3_AdiMhsd/      # File handling (.txt) & modul os
├── Modul4_AdiMhsd/      # Modul bawaan, modul kustom, paket, dan PIP
│   └── my_package/      # Paket kustom (modul1.py, __init__.py)
├── Modul5_AdiMhsd/      # Tipe data dasar, type casting, dan penanganan ValueError
├── Modul6_AdiMhsd/      # Paradigma prosedural, fungsional, dan pengenalan OOP
├── Modul7_AdiMhsd/      # Inheritance, super(), dan method overriding
├── Modul8_AdiMhsd/      # Enkapsulasi, access modifiers, dan @property
├── Modul9_AdiMhsd/      # Operator overloading (+, -, *, /)
├── Modul10_AdiMhsd/     # Magic methods (__init__, __str__, __repr__, __eq__, __len__, dll.)
├── Modul11_AdiMhsd/     # Destruktor (__del__) & pengelolaan resource file
├── Modul12_AdiMhsd/     # Multiple inheritance, multi-level inheritance, dan MRO
├── Modul13_AdiMhsd/     # Static variable vs instance variable
├── Modul14_AdiMhsd/     # @classmethod dan @staticmethod
├── .gitignore
├── requirements.txt
└── README.md
```

## Rincian Materi per Modul

### Modul 1 — Fungsi & Ruang Lingkup Variabel (`Modul1_AdiMhsd`)
- Perbandingan kode tanpa fungsi dan dengan fungsi: `NotFungsi.py`, `FungsiPython.py`, `Fuungsi_SalamPagi.py`.
- Parameter, *keyword arguments*, dan nilai balik: `Fungsi_2Parameter.py`, `Fungsi_Keyword.py`, `FungsiReturn.py`.
- Argumen fleksibel (`*args`) dan input pengguna: `Fungsi_ArgFleksibel.py`, `FungsiInput_ArgFleksibel.py`, `FungsiInput2_ArgFleksibel.py`.
- Ruang lingkup variabel global dan lokal: `FungsiVar_GlobalLocal.py`, `FungsiVar_GlobalLocal2.py`.

### Modul 2 — Manipulasi String (`Modul2_AdiMhsd`)
- Rangkuman seluruh operasi string dalam satu skrip: `ManipulasiString.py`.
- Skrip individual untuk setiap konsep: `String.py`, `StringEscape.py`, `StringIn.py`, `StringSlicing.py`, `StringLEN.py`, `StringStartswith.py`, `StringEndswith.py`, `StringCombine.py`, `StringPerkalian.py`, `StringFormatSpecifiers.py`, `StringFormat.py`, `StringF-Strings.py`, `StringSplitJoin.py`, `StringUpperCase.py`, `StringLowerCase.py`, `StringReverseCase.py`, `StringFind.py`, `StringReplace.py`, `StringStrip.py`, `StringCount.py` (serta berkas `String`).
- Latihan interaktif pengolahan string: `Latihan1.py` sampai `Latihan6.py`.
- Aplikasi pendaftaran pengguna sederhana dengan validasi panjang password dan peran (`admin`/`user`): `RegisterApps.py`.

### Modul 3 — File Handling (`Modul3_AdiMhsd`)
- Membaca file teks dengan `.read()` dan perulangan: `BacaFile.py`, `BacaFile2.py`, `BacaFile3.py`, `LoopFile.py`.
- Menulis dan menambahkan isi file: `TulisFile.py`, `BacaTulisFile.py`, `AppendFile.py`.
- Mengganti nama dan menghapus file menggunakan modul `os`: `RenameFile.py`, `HapusFile.py`.
- Latihan dan tugas terpadu: `Latihan.py` (membaca `data.txt`) dan `Tugas.py` (membuat, membaca, mengganti nama, lalu menghapus file).
- Berkas teks pendukung: `data.txt`, `data_baru.txt`, `Latihan1.txt`, `LatihanSaya.txt`.

### Modul 4 — Modul, Paket, & PIP (`Modul4_AdiMhsd`)
- Penggunaan modul bawaan `math` dan `datetime`: `ImportModul_BuiltIn.py`, `ImportModul_math.py`, `PaketModulBawaan.py`, `LatihanImportMath.py`, `LatihanImportDateTime.py`.
- Pembuatan dan impor modul kustom (kalkulator sederhana) serta aliasing: `matematika.py`, `main.py`, `AliasingModul.py`.
- Pembuatan dan impor paket kustom: `my_package/modul1.py`, `my_package/__init__.py`, `main_package.py`.
- Contoh algoritma akar kuadrat metode Newton-Raphson & tipe data dasar: `expl.py`, `ContohTipeData.py`.
- Penggunaan paket eksternal `requests` melalui PIP: `InstalPaketPIP.py`, `TestRequest.py`.

### Modul 5 — Tipe Data & Type Casting (`Modul5_AdiMhsd`)
- Tipe data dasar: `TipeData.py`.
- *Implicit* dan *explicit casting*: `CastingImplisit.py`, `CastingEksplisit.py`.
- Konversi tipe primitif: `CastingInt().py`, `CastingPloat().py`, `CastingStr().py`, `CastingBool().py`.
- Konversi tipe koleksi: `KonversiList().py`, `KonversiTuple().py`, `KonversiSet().py`, `KonversiDict().py`.
- Casting input dan penanganan error (`try`/`except ValueError`): `CastingInput.py`, `ErrorHandeling.py`.
- Latihan interaktif: `LatihanCasting.py` (luas persegi panjang), `LatihanCasting2.py` (dictionary data pengguna).

### Modul 6 — Paradigma Pemrograman & Pengenalan OOP (`Modul6_AdiMhsd`)
- Perbandingan tiga paradigma untuk menghitung luas segitiga: `Prosedural.py`, `Fungsional.py`, dan `OOP.py`.
- Aplikasi manajemen karyawan berbasis OOP (`Karyawan` dengan atribut kelas `bonus_tahunan` dan perhitungan total gaji): `ProgramManajemenKaryawan.py`.

### Modul 7 — Inheritance & Method Overriding (`Modul7_AdiMhsd`)
- Konsep dasar pewarisan tunggal dan bertingkat: `KonsepInheritance.py`, `SingleInheritance.py`, `PewarisanBertingkat.py`, `SubclassdariSuperclass.py`.
- Pemanggilan konstruktor/metode induk dengan `super()`: `MetodeSuper().py`.
- *Method overriding* dan catatan *overloading* di Python: `KonsepOverriding.py`, `OverridingMetode.py`, `LatihanOverriding.py`, `OverloadingTidakDidukungPython.py`.
- Latihan, studi kasus, dan tugas: `LatihanInheritance.py` (`Person`/`Student`/`Teacher`), `TokoOnlineInheritance.py` (`Product`/`Electronic`/`Clothing`), `TugasInheritance.py` (`Product`/`Book`/`Laptop`), `StudiKasusOverriding.py`, dan `TugasBankAccountOverriding.py` (perhitungan bunga `SavingsAccount` & `FixedDepositAccount`).

### Modul 8 — Enkapsulasi, Access Modifiers, & Property Decorators (`Modul8_AdiMhsd`)
- Atribut *public*, *protected* (`_`), *private* (`__`), dan *name mangling*: `KonsepEnkapsulasi.py`, `AccessModifiers.py`, `SingleDoubleUnderscore.py`.
- Penggunaan `@property` (getter & setter) dengan validasi: `PropertyDecorators.py`.
- Latihan, studi kasus, dan tugas:
  - `LatihanAccessModifiers.py`: kelas `BankAccount` interaktif (deposit, withdraw, validasi saldo).
  - `StudiKasusEnkapsulasi.py`: kelas `Pengguna` dengan validasi nomor telepon 12 digit angka.
  - `TugasAccessModifiers.py`: kelas `Student` dan `GraduateStudent` interaktif dengan validasi nilai 0–100.

### Modul 9 — Operator Overloading (`Modul9_AdiMhsd`)
- Overloading operator aritmatika (`+`, `-`, `*`, `/`) pada objek kustom:
  - `MagicMethodsOverloadOperator.py`: kelas `Vector` 2D (`+`, `-`).
  - `ObjekMenggunakanOperator.py`: kelas `Matrix` (`*`, `/` dengan pengecekan pembagian nol).
  - `Latihan_OperatorOverloadingVektor3D.py`: kelas `Vector3D` (`+`, `-`, perkalian skalar).
  - `StudiKasus.py`: kelas `ComplexNumber` (`+`, `-`, `*`).
  - `Tugas_KelasBilanganRasional.py`: kelas `Rational` (`+`, `-`, `*`, `/`) dengan penyederhanaan pecahan menggunakan `gcd`.

### Modul 10 — Magic Methods / Dunder Methods (`Modul10_AdiMhsd`)
- Contoh individual setiap *magic method*: `MagicMethod_init.py`, `MagicMethod_str.py`, `MagicMethod_repr.py`, `MagicMethod_eq.py`, `MagicMethod_len.py`, `MagicMethod_add.py`.
- Implementasi gabungan dan studi kasus: `Implementasi_MagicMethods.py`, `StudiKasus_ImplementasiMagicMethods.py` (kelas `Vector` dengan `__repr__`, `__add__`, `__mul__`, `__len__`).
- Latihan dan tugas: `Latihan_MagicMethod.py` (kelas `Rectangle`), `Tugas_MagicMethod.py` (kelas `Time` dengan format `HH:MM:SS`, perbandingan, dan penjumlahan waktu modulo 24 jam).

### Modul 11 — Destruktor (`__del__`) & Siklus Hidup Objek (`Modul11_AdiMhsd`)
- Konsep dasar dan pengaruh ruang lingkup terhadap destruktor: `KonsepDestruktor.py`, `DestruktorSkalaLingkup.py`, `DestruktorSkalaLingkup2.py`.
- Simulasi penutupan koneksi database: `LatihanDestruktor.py` (`KoneksiDatabase`).
- Pengelolaan penutupan file otomatis saat objek dihapus: `StudiKasus.py` (`FileManager` → `contoh.txt`) dan `TugasDestruktor.py` (`PengelolaFile` → `output.txt`).

### Modul 12 — Multiple Inheritance, Multi-level Inheritance, & MRO (`Modul12_AdiMhsd`)
- Pewarisan jamak, bertingkat, dan *Method Resolution Order* (`mro()`): `KonsepMultipleInheritance.py`, `MultiLevelInheritancePadaPython.py`, `MethodResolutionOrder.py`.
- Latihan, studi kasus, dan tugas:
  - `Latihan.py`: hierarki `Animal`, `Bird`, `Fish`, dan `Penguin`.
  - `StudiKasus.py`: `Application` mewarisi `Logger` dan `Authenticator`.
  - `Tugas.py`: hierarki *diamond* `Device` → `Phone`, `Computer` → `Smartphone` beserta cetak `Smartphone.mro()`.

### Modul 13 — Static Variable & Instance Variable (`Modul13_AdiMhsd`)
- Perbedaan dan cara akses variabel statis (kelas) vs variabel instance: `VariabelStatis.py`, `VariabelInstance.py`, `AksesStaticVariable_InstanceVariable.py`.
- Implementasi dan studi kasus: `ImplementasiStaticVariabledanPenggunaannya.py` (`Kalkulator` dengan `pi`), `StudiKasus.py` (`Pegawai` dan efek *shadowing* atribut kelas oleh atribut instance).
- Aplikasi interaktif berbasis menu: `Latihan.py` (statistik jumlah & rata-rata harga `Buku`) dan `Tugas.py` (sistem manajemen `Perusahaan` & `Karyawan` termasuk kenaikan gaji).

### Modul 14 — `@classmethod` & `@staticmethod` (`Modul14_AdiMhsd`)
- Pengenalan dan perbandingan: `ClassMethod.py`, `CLS_PenggantiSelf.py`, `StaticMethod.py`, `PerbedaanStaticMethod_MetodeBiasa.py`, `ClassmethodVSStaticmethod.py`.
- Studi kasus dan latihan:
  - `Case_StaticMethod.py`: `DateUtils` (cek tahun kabisat dan jumlah hari per bulan).
  - `Latihan.py`: `GeometryCalculator` interaktif dengan penghitung dan reset total kalkulasi.
  - `StudiKasus.py`: `AppConfig` untuk mengubah konfigurasi global (`debug_mode`, `log_level`).
- Tugas: `Tugas.py` dan `TUGAS2.py` — sistem perpustakaan (`Book` & `Library`) dengan validasi ISBN-13 menggunakan `@staticmethod` dan pengelolaan koleksi buku menggunakan `@classmethod` (versi interaktif berbasis menu pada `TUGAS2.py`).

## Prasyarat & Cara Menjalankan

### Prasyarat
- **Python 3.12+** (telah diuji pada **Python 3.14.4**).
- Paket eksternal **`requests`** (khusus untuk `InstalPaketPIP.py` dan `TestRequest.py` pada `Modul4_AdiMhsd`), tercantum pada [requirements.txt](./requirements.txt).

### Membuat & Mengaktifkan Virtual Environment (`.vnv`)
```powershell
python -m venv .vnv
.\.vnv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Menjalankan Program
Disarankan masuk ke direktori modul terlebih dahulu agar impor lokal (seperti `matematika` dan `my_package`) berjalan dengan benar:

```powershell
cd Modul14_AdiMhsd
..\.vnv\Scripts\python.exe TUGAS2.py
```

Contoh lain:

```powershell
cd Modul4_AdiMhsd
..\.vnv\Scripts\python.exe main.py
```

```powershell
cd Modul10_AdiMhsd
..\.vnv\Scripts\python.exe Tugas_MagicMethod.py
```

## Catatan Penting

- **Path portabel pada Modul 3**: Seluruh skrip di `Modul3_AdiMhsd` (serta `StudiKasus.py` dan `TugasDestruktor.py` pada `Modul11_AdiMhsd`) sudah menggunakan `pathlib.Path(__file__).parent` dengan `encoding="utf-8"` sehingga dapat dijalankan dari direktori mana saja tanpa bergantung pada path absolut.
- **Virtual environment & cache**: Folder `.vnv/`, `env/`, dan `__pycache__/` dikecualikan dari repositori melalui [.gitignore](./.gitignore). Gunakan folder `.vnv` di root workspace dan instal dependensi dari [requirements.txt](./requirements.txt).
- **Kompatibilitas Python 3.12+ & perbaikan bug**: Seluruh kode telah diperiksa dan diperbaiki agar berjalan bersih pada Python 3.12+ (tanpa `SyntaxWarning` maupun error runtime), termasuk perbaikan pada `Modul3_AdiMhsd/HapusFile.py`, `Modul3_AdiMhsd/BacaFile3.py`, `Modul3_AdiMhsd/RenameFile.py`, `Modul4_AdiMhsd/InstalPaketPIP.py`, `Modul4_AdiMhsd/TestRequest.py`, `Modul5_AdiMhsd/CastingPloat().py`, `Modul7_AdiMhsd/OverloadingTidakDidukungPython.py`, `Modul11_AdiMhsd/DestruktorSkalaLingkup.py`, `Modul11_AdiMhsd/DestruktorSkalaLingkup2.py`, `Modul14_AdiMhsd/Tugas.py`, dan `Modul14_AdiMhsd/TUGAS2.py`.
