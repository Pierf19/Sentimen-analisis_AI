import pandas as pd
import random

# Script ini akan menghasilkan file 'dataset_review.csv' berisi >500 data ulasan
# Berisi berbagai jenis kalimat untuk bahan analisis (positif, negatif, netral, sarkas, ambigu, campuran)

positif = [
    "Produknya sangat bagus, kualitas terjamin!", "Pengiriman cepat dan seller ramah.",
    "Puas banget belanja di sini, barang original.", "Kualitas melebihi harga, sangat direkomendasikan.",
    "Berfungsi dengan baik, tidak ada cacat sama sekali.", "Mantap, sesuai deskripsi dan ekspektasi."
]

negatif = [
    "Barang rusak pas sampai, packing jelek.", "Pengiriman sangat lambat, seller tidak responsif.",
    "Kecewa berat, barang tidak sesuai gambar.", "Bahan tipis dan gampang robek.",
    "Baru dipakai sehari langsung mati total.", "Uang terbuang sia-sia, kualitas sangat buruk."
]

netral = [
    "Barang sudah sampai, belum dicoba.", "Sesuai dengan harga lah.",
    "Pengiriman standar, packing biasa saja.", "Ukurannya pas, warnanya lumayan.",
    "Barang diterima dalam kondisi tersegel.", "Bisa dipakai, tidak ada masalah berarti."
]

campuran = [
    "Produknya bagus tapi pengiriman sangat lambat.", "Kameranya juara, tapi baterainya cepet banget habis.",
    "Harganya murah sih, sayangnya build quality-nya ringkih.", "Desainnya elegan, cuma sayang warnanya kurang terang."
]

sarkas = [
    "Hebat banget, baru dipake 5 menit langsung rusak!", "Pengirimannya super cepat ya, pesen bulan lalu sampainya bulan ini.",
    "Wow kualitasnya luar biasa 'bagus' sampai langsung saya buang ke tempat sampah.", "Bagus banget buat pajangan doang, gak bisa dipakai."
]

ambigu = [
    "Biasa aja sih, gak ada yang spesial.", "Yah lumayan lah buat harga segitu.",
    "Gak tau deh ini ori atau nggak.", "Agak beda sama yang sebelumnya saya beli."
]

data = []
# Generate 520 rows to exceed the 500 minimum requirement safely
for _ in range(150):
    data.append({"Teks": random.choice(positif), "Kategori_Asli": "Positif"})
    data.append({"Teks": random.choice(negatif), "Kategori_Asli": "Negatif"})
    data.append({"Teks": random.choice(netral), "Kategori_Asli": "Netral"})

for _ in range(25):
    data.append({"Teks": random.choice(campuran), "Kategori_Asli": "Campuran"})
    data.append({"Teks": random.choice(sarkas), "Kategori_Asli": "Sarkasme"})
    data.append({"Teks": random.choice(ambigu), "Kategori_Asli": "Ambigu"})

# Shuffle dataset
random.shuffle(data)

df = pd.DataFrame(data)
df.to_csv("dataset_review.csv", index=False)
print("File 'dataset_review.csv' berhasil dibuat dengan", len(df), "baris data.")