# MediaDownloader

Website downloader bergaya modern dark mode berbasis Python Flask dan yt-dlp. Project ini dibuat sebagai starter project untuk belajar Python, Flask, HTML, CSS, dan GitHub.

## Fitur

- Antarmuka web sederhana dan responsif.
- Menerima tautan publik dari sejumlah platform yang tercantum di `app.py`.
- Mengunduh satu item (bukan playlist).
- Batas ukuran file 100 MB.
- Tidak menggunakan cookie browser, login, proxy, atau mekanisme untuk melewati DRM/pembatasan akses.

**Penting:** dukungan platform dapat berubah sewaktu-waktu. Tidak semua tautan atau jenis media akan berhasil. Gunakan hanya untuk konten milik sendiri atau yang secara jelas diizinkan pemiliknya, dan patuhi hukum serta ketentuan platform.

## Persyaratan

- Python 3.10 atau lebih baru
- pip

## Menjalankan di komputer

1. Unduh atau clone repository ini.
2. Buka terminal di folder project.
3. Buat virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Aktifkan virtual environment:

   **Windows:**
   ```bash
   .venv\Scripts\activate
   ```

   **macOS/Linux:**
   ```bash
   source .venv/bin/activate
   ```

5. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

6. Jalankan aplikasi:

   ```bash
   python app.py
   ```

7. Buka `http://127.0.0.1:5000` di browser.

## Publikasikan ke GitHub

1. Buat akun di https://github.com jika belum punya.
2. Klik **New repository**.
3. Beri nama `MediaDownloader`.
4. Pilih **Public** jika ingin project dapat dilihat semua orang.
5. Jangan centang opsi untuk membuat README baru karena project ini sudah memilikinya.
6. Di terminal pada folder project, jalankan:

   ```bash
   git init
   git add .
   git commit -m "Initial MediaDownloader project"
   git branch -M main
   git remote add origin https://github.com/USERNAME/MediaDownloader.git
   git push -u origin main
   ```

   Ganti `USERNAME` dengan username GitHub milikmu.

## Catatan keamanan sebelum dipublikasikan sebagai layanan umum

Project ini adalah starter untuk belajar dan pengujian lokal, bukan layanan produksi. Jika ingin dibuka untuk publik, tambahkan rate limiting, antrean pekerjaan, batas waktu dan kuota per pengguna, pemindaian file, logging yang aman, serta proteksi penyalahgunaan. Jangan menyimpan file unduhan lebih lama dari yang diperlukan. Periksa juga ketentuan setiap platform dan aturan hak cipta di wilayah operasionalmu.

## Lisensi

Pilih dan tambahkan lisensi yang sesuai sebelum menerima kontribusi atau mendistribusikan project lebih lanjut.
