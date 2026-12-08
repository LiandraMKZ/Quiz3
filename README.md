# 📐 Kalkulator Pertidaksamaan Linear dan Harga Mutlak

Aplikasi matematika interaktif berbasis Python untuk menyelesaikan pertidaksamaan linear dan pertidaksamaan harga mutlak. Aplikasi ini menampilkan hasil perhitungan dalam bentuk Himpunan Penyelesaian (HP), grafik, dan garis bilangan.

## 1. Deskripsi Aplikasi

Aplikasi Kalkulator Pertidaksamaan Linear dan Harga Mutlak merupakan aplikasi matematika interaktif berbasis Python yang digunakan untuk menyelesaikan pertidaksamaan linear dan pertidaksamaan harga mutlak.

Aplikasi ini dibuat menggunakan:
- **Python** sebagai bahasa pemrograman utama.
- **Streamlit** sebagai antarmuka pengguna.
- **Matplotlib** untuk visualisasi grafik dan garis bilangan.
- **NumPy** untuk membantu operasi numerik.

### Fitur Utama

- Input pertidaksamaan linear berbentuk `ax + b` terhadap `c`.
- Input pertidaksamaan harga mutlak berbentuk `|ax + b|` terhadap `c`.
- Mendukung empat tanda pertidaksamaan: `<`, `<=`, `>`, dan `>=`.
- Menampilkan langkah-langkah penyelesaian.
- Menampilkan Himpunan Penyelesaian (HP) dalam notasi interval.
- Menampilkan grafik pertidaksamaan.
- Menampilkan garis bilangan dengan bulatan penuh, bulatan kosong, dan arsiran daerah penyelesaian.
- Menangani kasus khusus berupa himpunan kosong dan seluruh bilangan real.

## 2. Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat sudah memiliki:

- Python 3.
- Pip (Python Package Installer).
- Koneksi internet untuk instalasi library.

## 3. Instalasi

### 3.1 Clone Repository

Jika proyek tersedia di GitHub, jalankan:

```bash
git clone URL_REPOSITORY
```

Kemudian masuk ke folder proyek:

```bash
cd NAMA_FOLDER
```

Jika belum menggunakan GitHub, cukup simpan file program di dalam satu folder.

### 3.2 Instalasi Library

Buka CMD atau terminal, kemudian jalankan perintah:

```bash
pip install streamlit matplotlib numpy
```

Perintah tersebut akan menginstal seluruh library yang dibutuhkan aplikasi.

## 4. Cara Menjalankan Aplikasi

Pastikan file program sudah tersimpan dengan nama `Quiz 3.py`.

Jalankan perintah berikut melalui CMD atau terminal:

```bash
py -m streamlit run "Quiz 3.py"
```

Jika file berada di lokasi lain, sesuaikan alamat file dengan lokasi penyimpanannya.

Setelah berhasil dijalankan, aplikasi akan terbuka melalui browser secara otomatis.

Alamat lokal aplikasi:

```text
http://localhost:8501
```

## 5. Petunjuk Penggunaan

### 5.1 Memilih Jenis Pertidaksamaan

Pada halaman utama, pengguna dapat memilih dua jenis pertidaksamaan:

- **Linear:** Untuk menyelesaikan pertidaksamaan berbentuk `ax + b` dengan tanda perbandingan terhadap `c`.
- **Harga Mutlak:** Untuk menyelesaikan pertidaksamaan berbentuk `|ax + b|` dengan tanda perbandingan terhadap `c`.

### 5.2 Memasukkan Nilai Variabel

Pengguna harus mengisi tiga nilai berikut:

| Input | Keterangan |
|---|---|
| Nilai a | Koefisien variabel x |
| Nilai b | Konstanta pada pertidaksamaan |
| Nilai c | Nilai pembanding |

### 5.3 Memilih Tanda Pertidaksamaan

Pilih salah satu tanda yang tersedia:

| Tanda | Keterangan |
|---|---|
| `<` | Kurang dari |
| `<=` | Kurang dari atau sama dengan |
| `>` | Lebih dari |
| `>=` | Lebih dari atau sama dengan |

### 5.4 Menghitung Penyelesaian

Setelah semua input dimasukkan, tekan tombol **Hitung Penyelesaian**.

Aplikasi akan memproses input dan menampilkan:

1. Langkah-langkah penyelesaian.
2. Himpunan Penyelesaian (HP).
3. Grafik pertidaksamaan.
4. Garis bilangan beserta arsiran daerah penyelesaian.


## 6. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Membuat antarmuka aplikasi |
| Matplotlib | Membuat grafik dan garis bilangan |
| NumPy | Operasi numerik dan pengolahan data angka |

## 7. Penggunaan AI

Dalam proses pengembangan aplikasi ini, digunakan perangkat kecerdasan buatan berikut:

**Nama perangkat AI:** ChatGPT (OpenAI).

**Tujuan penggunaan:**
- Membantu menyusun struktur kode Python.
- Membantu memahami algoritma penyelesaian pertidaksamaan.
- Membantu mengembangkan visualisasi grafik dan garis bilangan.
- Membantu menjelaskan fungsi-fungsi program.

Seluruh hasil pengembangan diperiksa dan diuji kembali untuk memastikan ketepatan perhitungan matematika serta kesesuaian fungsi aplikasi dengan ketentuan tugas.

---

**Proyek Akademik – Studi Kasus B: Pertidaksamaan dan Harga Mutlak**
