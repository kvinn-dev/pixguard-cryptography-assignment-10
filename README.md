# PixGuard – Implementasi Tugas Kriptografi 10

Implementasi sederhana PixGuard menggunakan bahasa pemrograman Python untuk memenuhi tugas mata kuliah Kriptografi pertemuan 10. Proyek ini mendemonstrasikan pengamanan pesan rahasia melalui kombinasi algoritma **AES-128-GCM**, derivasi kunci **PBKDF2-HMAC-SHA256**, dan teknik steganografi **Least Significant Bit (LSB)** pada citra digital.

## Fitur

- **Derivasi Kunci:** Menghasilkan kunci enkripsi 128-bit menggunakan PBKDF2-HMAC-SHA256.
- **Enkripsi:** Mengamankan pesan rahasia menggunakan AES-128-GCM.
- **Steganografi:** Menyisipkan pesan terenkripsi ke dalam kanal RGB piksel gambar menggunakan metode LSB.
- **Ekstraksi dan Dekripsi:** Mengambil kembali pesan tersembunyi dan mengembalikannya ke bentuk aslinya menggunakan passphrase yang sesuai.

## Teknologi yang Digunakan

- Python 3
- PyCryptodome
- Pillow (PIL)

## Cara Menjalankan Program

### 1. Clone Repository

Unduh repository ke komputer menggunakan perintah berikut:

```bash
git clone https://github.com/kvinn-dev/pixguard-cryptography-assignment-10.git
```

### 2. Membuat Virtual Environment

Virtual environment digunakan untuk memisahkan library yang dibutuhkan oleh program dari lingkungan Python utama.

**macOS / Linux**

```bash
python3 -m venv venv
```

**Windows**

```cmd
python -m venv venv
```

### 3. Mengaktifkan Virtual Environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows (Command Prompt)**

```cmd
venv\Scripts\activate
```

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Menginstal Library

Setelah virtual environment aktif, instal seluruh library yang dibutuhkan menggunakan perintah:

```bash
pip install pycryptodome pillow
```

### 5. Menjalankan Program

Setelah seluruh persiapan selesai, jalankan program menggunakan perintah berikut.

**macOS / Linux**

```bash
python3 main.py
```

**Windows**

```cmd
python main.py
```

Jika berhasil, program akan menampilkan menu utama berikut:

```text
=== PIXGUARD ===
1. Enkripsi dan sisipkan pesan
2. Ekstraksi dan dekripsi pesan
Pilih menu:
```

## Panduan Penggunaan

### 1. Enkripsi dan Penyisipan Pesan

Untuk mengenkripsi pesan dan menyisipkannya ke dalam gambar, lakukan langkah berikut:

1. Pilih menu `1`.
2. Masukkan lokasi gambar yang akan digunakan sebagai media penyisipan.
3. Masukkan pesan rahasia yang ingin diamankan.
4. Masukkan passphrase untuk proses enkripsi.
5. Program akan melakukan derivasi kunci, enkripsi pesan, dan penyisipan payload ke dalam gambar.
6. Hasil pemrosesan disimpan dalam bentuk file PNG dengan nama `pixguard_output.png`, sesuai konfigurasi nama keluaran pada kode program.

### 2. Ekstraksi dan Dekripsi Pesan

Untuk mengambil kembali pesan rahasia, lakukan langkah berikut:

1. Jalankan kembali program dan pilih menu `2`.
2. Masukkan lokasi file PNG hasil penyisipan pesan.
3. Masukkan passphrase yang sama dengan yang digunakan pada proses enkripsi.
4. Program akan mengekstraksi payload tersembunyi dan melakukan proses dekripsi.
5. Apabila passphrase dan data autentikasi sesuai, pesan asli akan ditampilkan pada Terminal.

## Catatan Penting

- Gunakan passphrase yang sama pada proses enkripsi dan dekripsi.
- File hasil penyisipan harus dipertahankan dalam format PNG agar data LSB tidak rusak.
- Hindari mengubah ukuran, mengompresi ulang, atau mengedit gambar hasil penyisipan karena dapat merusak pesan tersembunyi.
- Passphrase tidak disimpan di dalam gambar hasil penyisipan.
- Program ini dibuat untuk keperluan pembelajaran dan demonstrasi konsep kriptografi serta steganografi. Metode LSB tidak menjamin gambar bebas dari deteksi steganalisis.

## Tujuan Pengembangan

Proyek ini dikembangkan sebagai implementasi akademik untuk mempelajari penerapan algoritma kriptografi simetris dan teknik steganografi dalam pengamanan komunikasi pesan rahasia.
