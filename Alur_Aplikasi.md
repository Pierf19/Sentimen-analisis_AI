# Alur Aplikasi AI Sentiment Analysis Dashboard

Aplikasi ini bertujuan untuk melakukan analisis sentimen (mengklasifikasikan teks menjadi Positif, Negatif, atau Netral) menggunakan model bahasa besar (LLM) Google Gemini. Berikut adalah penjelasan alur kerja dari keseluruhan proyek ini:

## 1. Persiapan Data (`analyze.py`)
File ini merupakan skrip bantuan untuk menghasilkan dataset secara otomatis (dummy data).
- **Proses**: Skrip mencampur berbagai jenis kalimat ulasan (positif, negatif, netral, campuran, sarkasme, dan ambigu).
- **Output**: Menghasilkan file CSV (`dataset_review.csv`) yang berisi lebih dari 500 baris data teks beserta kategori aslinya. Dataset ini nantinya bisa digunakan untuk diunggah ke dalam dashboard.

## 2. Dashboard Aplikasi (`app.py`)
File ini adalah inti dari aplikasi berbasis antarmuka web yang dibangun menggunakan **Streamlit**.

### A. Konfigurasi Awal
- Mengatur tata letak halaman dan judul dashboard.
- Memuat API Key Google Gemini. Jika kunci valid, aplikasi terhubung dengan model `gemini-2.5-flash`.

### B. Fitur: Analisis dari Dataset CSV
Alur ketika pengguna menggunakan fitur ini:
1. **Upload File**: Pengguna mengunggah file CSV (misalnya hasil dari `analyze.py` atau `dataset_sentimen_hail_mary.csv`) yang memiliki kolom bernama `Teks`.
2. **Pengaturan Limit**: Pengguna dapat mengatur jumlah data yang ingin dianalisis (untuk menghindari limit API gratis dari Gemini).
3. **Proses Analisis**: Aplikasi membaca teks baris demi baris, lalu mengirimkan *prompt* ke Google Gemini untuk meminta klasifikasi sentimennya.
   - *Catatan: Terdapat delay 3 detik setiap pengiriman untuk mencegah error "Rate Limit" (429) dari API gratis.*
4. **Hasil & Visualisasi**: Setelah selesai, hasil prediksi ditampilkan dalam bentuk tabel, beserta grafik distribusi sentimen (Pie Chart) dan jumlah tiap sentimen (Bar Chart) menggunakan Plotly.

## Kesimpulan Alur
Secara ringkas, alurnya adalah: **Siapkan/Input Data CSV ➔ Ekstrak Teks ➔ Kirim ke Gemini API ➔ Terima Prediksi Sentimen ➔ Tampilkan Hasil & Visualisasi di Dashboard Streamlit.**