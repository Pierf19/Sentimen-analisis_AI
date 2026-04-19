# Laporan Tugas Artificial Intelligence: Sentiment Analysis menggunakan Gemini LLM (Film: "Hail Mary Project")

**Nama Project:** AI Sentiment Analysis Dashboard dengan Gemini LLM  
**Deskripsi Sistem:** Sistem sederhana ini dibangun menggunakan framework Streamlit dan memanfaatkan **Google Gemini 2.5 Flash LLM** untuk melakukan klasifikasi sentimen pada kumpulan teks. Sistem mendukung dua sumber input data:
1. **Dataset CSV:** File berisi teks ulasan dan respons penonton terkait tayangan/film *"Hail Mary Project"* dengan spesifikasi ratusan data (lebih dari 500 baris).
2. **Web Scraping:** Ekstraksi komponen teks otomatis dari sebuah URL menggunakan BeautifulSoup yang selanjutnya dianalisis kalimat per kalimat.

Sistem memberikan luaran berupa klasifikasi sentimen teks ke dalam kelas **POSITIF, NEGATIF, atau NETRAL**, serta dilengkapi Visualisasi Dashboard berupa pie chart dan bar chart menggunakan Plotly.

---

## 1. Decision Making Analysis pada Gemini LLM

### Bagaimana Gemini Menentukan Keputusan?
Gemini merupakan _Large Language Model_ yang tidak bekerja berdasarkan pencocokan kata (rule-based) sederhana, melainkan menggunakan representasi _embedding_ kontekstual dari arsitektur Transformer. Ketika menerima _prompt_ analisis sentimen, AI ini melakukan evaluasi terhadap:
- **Konteks Kalimat dan Kata Kunci Dominan:** Gemini memecah teks ke dalam token. Kata dengan bobot emosi yang kuat akan mendominasi hasil klasifikasi. Misalnya, pada kalimat _"Hail Mary Project ok untuk nonton bareng teman tapi bukan favorit"_, tidak ada luapan emosi agresif, sehingga LLM memberikan *confidence rating* ke arah **Netral**.
- **Ambigu dan Confidence Reasoning:** Jika terdapat kalimat seperti _"Hail Mary Project begitulah, standar film Indonesia kebanyakan"_, Gemini mencari pola linguistik serupa di dalam model pre-training datanya. Kalau distribusi kemungkinannya sejajar/sulit ditentukan, Gemini cenderung menjatuhkannya pada spektrum sentimen yang aman yaitu **Netral**.

**Studi Kasus:** _“Hail Mary Project berhasil di sisi emosi tapi gagal di sisi logika cerita”_
- **Kenapa AI bisa memilih Positif/Negatif/Netral?** Kalimat di atas memiliki **concession alignment** (penggunaan kata kontras "tapi"). AI seringkali memberikan atensi lebih (attention weights) pada sub-klausa terakhir, sehingga berpotensi diklasifikasikan dominan sebagai **Negatif** (fokus pada "gagal di logika cerita"). Namun, instruksi prompt juga sangat berpengaruh. Jika instruksinya tidak memfasilitasi kategori *Campuran* (Mixed), pola tebakan AI bisa sangat bergantung pada inisialisasi sesi atau variansi *temperature text generation*.
- **Efektivitas AI:** Sangat efektif untuk sentimen biner (eksplisit Positif/Negatif), namun sering gagal menangkap nuansa teks satiris tanpa parameter prompt yang detail.
- **Konsistensi & Prompt:** Model dapat saja tidak konsisten, yakni sesekali menebak Negatif dan sesekali Positif untuk Teks Campuran berbobot rata, layaknya melempar koin di titik *confidence threshold*. Semakin ketat prompt (misalnya: ditambahkan *few-shot learning*), semakin konsisten AI.
- **Kapan LLM Gagal?** LLM akan gagal atau menghasilkan *hallucination* penentuan saat berhadapan dengan ekspresi ambigu, slang lokal yang berevolusi pesat, dan konotasi metafora kompleks.

---

## 2. Analisis Kelemahan AI Decision Making (Kasus Salah Klasifikasi)

Berdasarkan dataset pengujian *(dataset_sentimen_hail_mary.csv)*, mahasiswa mengidentifikasi 3 fenomena utama yang menjadi 'titik buta' bagi LLM dalam skema _Zero-shot Classification_:

### A. Sarcasm (Gaya Bahasa Sindiran)
- **Teks Dataset:**  
  _"Hebat banget Hail Mary Project, baru 20 menit gue udah mau cabut."_  
  _"Wow Hail Mary Project bagus banget ya, makanya bioskopnya kosong."_  
- **Analisis AI:** Model sering kali terkecoh oleh _attention bias_ terkuat dari token awal (seperti kata **"Hebat banget"** atau **"bagus banget"**) lalu langsung mendiskontokan paruh terakhir kalimat sebagai Positif.
- **Kelemahan:** Mengartikan kata bermuatan kuat secara literal ketimbang sarkastik karena ketiadaan _tone_ vokal (_missing prosodic context_). Kemampuan model memahami pragmatik (niat asik pembicara) sangat rentan di area ini.

### B. Kalimat Ambigu (Makna Ganda / Interpretasi Terbuka)
- **Teks Dataset:**  
  _"Hail Mary Project membuat gue berpikir banyak, tapi gue gak tau ke mana."_  
  _"Hail Mary Project berbeda, apakah itu baik atau buruk, gue belum tahu."_  
- **Analisis AI:** AI sering secara paksa menetapkan ke satu kelas spesifik secara _random_ (bisa tebak Positif hari ini, besok tebak Negatif).
- **Kelemahan:** _Semantic shifting_. Kalimat yang bersifat evaluasi _open-ended_ membuat AI tidak punya *ground-truth*. Tanpa arahan prompt yang mengizinkan *output* label 'Ambigu', sistem ini memaksa kluster tidak valid masuk ke 3 kategori utama (Positif/Negatif/Netral), mencederai akurasi dataset secara matematis.

### C. Campuran Sentiment (Mixed Sentiments)
- **Teks Dataset:**  
  _"Soundtrack Hail Mary Project luar biasa tapi storynya membingungkan."_  
  _"Visual oke tapi karakter Hail Mary Project kurang dikembangkan."_  
- **Analisis AI:** Terjebak dalam limitasi diskrit. Karena model mendeteksi adanya sentimen Positif ("Visual oke") secara berbarengan dengan Negatif ("karakter kurang dikembangkan"), respon hasil AI bisa bias dipengaruhi mana yang lebih mudah di-*retrieve* lebih dulu oleh mekanisme *Self-Attention* nya.
- **Kelemahan:** Tanpa *Multi-label Classification* / kelas _Mixed_ di arsitektur prompt (*app.py*), resolusi batas untuk sentimen bernuansa jamak gagal dipenuhi, berakibat pada pengkategorian paksa yang memiskinkan nilai analitik sesungguhnya dari sentimen penonton ("hit-or-miss probability").

---

## 3. Bonus: Visualisasi Dashboard
Pada aplikasi `app.py` baris (115-124), fitur agregasi sentimen telah tervalidasi serta terintegrasi visual. Prediksi LLM seketika diekstrak menjadi **Pie Chart** (untuk mengiris persentase pembagian sentimen secara proporsional) dan **Bar Chart** (untuk hitungan absolut batang) yang bersifat _Interactive_. Alat ini didevelop murni memakai **Plotly Express**, sehingga sangat memudahkan end-user dan validator AI membaca distribusi perilaku data *Hail Mary Project* secara *real-time*.

---
**Catatan Pengumpulan:** 
File `.csv` baru (`dataset_sentimen_hail_mary.csv`), beserta `.py` (_Script_), dan Laporan (.md/.pdf) ini siap dikumpulkan.
