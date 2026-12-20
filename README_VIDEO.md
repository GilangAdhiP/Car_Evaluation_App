# Car Evaluation System — Panduan Video Presentasi

**Judul:** Klasifikasi Kelayakan Mobil Menggunakan Perbandingan Algoritma Decision Tree, Random Forest, dan K-Nearest Neighbors (KNN)

**Repository:** https://github.com/GilangAdhiP/Car_Evaluation_App

**Dataset:** https://www.kaggle.com/datasets/elikplim/car-evaluation-data-set

**Durasi usulan:** 10–12 menit. Bagikan segmen sesuai jumlah anggota. Gunakan rekaman layar 1080p, 30 FPS, dan narasi yang jelas. Durasi bukan ketentuan resmi dosen.

## 1. Pembukaan dan tujuan
**Tampilkan:** judul, identitas kelompok, dan tujuan penelitian.

**Narasi:** Pada kesempatan ini kelompok kami mempresentasikan sistem klasifikasi kelayakan mobil menggunakan tiga algoritma Machine Learning. Tujuannya adalah membandingkan Decision Tree, Random Forest, dan KNN, memilih model terbaik, serta mengimplementasikannya dalam website Streamlit. Sistem membantu memahami penilaian kendaraan berdasarkan kriteria dalam dataset, bukan menggantikan inspeksi kendaraan.

## 2. Dataset
**Tampilkan:** notebook `Car_Evaluation_Machine_Learning.ipynb`, bagian pemuatan data, tabel awal dan ukuran dataset.

**Narasi:** Dataset Car Evaluation diperoleh melalui Kaggle dan terdiri dari 1.728 data, enam fitur kategorikal dan satu target. Fitur meliputi harga pembelian, biaya perawatan, jumlah pintu, kapasitas penumpang, ukuran bagasi, dan tingkat keamanan. Target terdiri dari Unacceptable, Acceptable, Good, dan Very Good.

## 3. EDA dan preprocessing
**Tampilkan:** pemeriksaan missing value, duplikasi, distribusi kelas, pembagian data dan pipeline.

**Narasi:** Tidak ditemukan data kosong maupun duplikat. Distribusi kelas tidak seimbang: Unacceptable 1.210, Acceptable 384, Good 69, dan Very Good 65. Karena itu kami menggunakan F1 Macro untuk pemilihan model. Data dibagi secara stratifikasi menjadi 1.382 data training dan 346 data testing. One-Hot Encoding digunakan dalam Pipeline agar fitur kategorikal dapat diproses dan preprocessing dipelajari dari data training pada setiap fold.

## 4. Training dan tuning
**Tampilkan:** kode ketiga model, hasil cross-validation awal, GridSearchCV dan parameter terbaik.

**Narasi:** Decision Tree menggunakan aturan berbentuk pohon, Random Forest menggabungkan sejumlah pohon, sedangkan KNN menggunakan kedekatan dengan data lain. Ketiganya dibandingkan menggunakan lima fold cross-validation dengan F1 Macro. GridSearchCV mencari konfigurasi terbaik pada data training.

| Model | Parameter terbaik | F1 Macro CV awal | F1 Macro CV setelah tuning |
|---|---|---:|---:|
| Decision Tree | entropy, max_depth=None | 89,08% | 94,97% |
| Random Forest | 100 pohon, max_depth=None | 83,57% | 83,57% |
| KNN | 9 tetangga, weights=distance | 67,34% | 73,43% |

## 5. Evaluasi
**Tampilkan:** tabel evaluasi, diagram, classification report dan confusion matrix di Colab.

| Model | Accuracy | Precision Macro | Recall Macro | F1 Macro |
|---|---:|---:|---:|---:|
| Decision Tree | 99,13% | 96,55% | 97,43% | 96,84% |
| Random Forest | 96,82% | 91,02% | 89,24% | 89,69% |
| KNN | 92,49% | 90,26% | 72,68% | 78,36% |

**Narasi:** Accuracy menunjukkan proporsi prediksi benar. Precision Macro merata-ratakan ketepatan prediksi setiap kelas, Recall Macro merata-ratakan kemampuan mengenali setiap kelas, dan F1 Macro merata-ratakan F1 setiap kelas. Decision Tree memperoleh hasil terbaik pada cross-validation dan hasil testing mendukung pemilihan tersebut. Dari 346 data testing, Decision Tree memprediksi 343 dengan benar, Random Forest 335, dan KNN 320. Accuracy tinggi saja belum cukup pada dataset tidak seimbang, sehingga F1 Macro juga penting.

## 6. Implementasi dan deployment
**Tampilkan:** repository GitHub dan file aplikasi.

| File | Fungsi |
|---|---|
| `Car_Evaluation_Machine_Learning.ipynb` | Penelitian dan pelatihan |
| `car_evaluation_model.pkl` | Pipeline model terbaik |
| `model_info.json` | Informasi model dan metrik |
| `model_comparison.json` | Hasil perbandingan |
| `app.py` | Aplikasi Streamlit |
| `requirements.txt` | Dependensi aplikasi |

**Narasi:** Pipeline Decision Tree disimpan menggunakan joblib. Aplikasi Python dibuat menggunakan Streamlit, disimpan di GitHub, dan dideploy melalui Streamlit Community Cloud sehingga dapat diakses melalui browser.

## 7. Demonstrasi website
**Tampilkan:** aplikasi Streamlit yang sebenarnya. Jangan tampilkan token, secrets atau kredensial saat merekam.

### Dashboard
Buka Dashboard dan tunjukkan 1.728 data, enam fitur, empat kelas, serta metrik model terbaik.

**Narasi:** Dashboard menyajikan ringkasan dataset dan performa Decision Tree.

### Prediksi Mobil
Masukkan kombinasi berikut, klik Prediksi Kelayakan, lalu tampilkan hasil aktual.

| Input | Contoh A | Contoh B | Contoh C |
|---|---|---|---|
| Harga | Rendah | Sedang | Sedang |
| Perawatan | Rendah | Tinggi | Rendah |
| Pintu | 2 | 4 | 4 |
| Penumpang | 2 orang | 4 orang | 4 orang |
| Bagasi | Kecil | Sedang | Besar |
| Keamanan | Rendah | Tinggi | Tinggi |
| Ekspektasi | Unacceptable | Acceptable | Very Good |

**Narasi:** Pengguna memilih enam kriteria lalu menekan tombol prediksi. Sistem menggunakan pipeline Decision Tree untuk menghasilkan kelas dan probabilitas prediksi. Pada contoh Very Good, hasil yang sebelumnya diperoleh adalah probabilitas 100 persen. Angka ini merupakan estimasi model, bukan jaminan kondisi kendaraan nyata. Perlihatkan hasil aktual setiap pengujian; jika ingin menampilkan kelas Good, gunakan contoh yang sudah diverifikasi di notebook atau aplikasi.

### Evaluasi Model
Tampilkan tabel persentase, diagram batang berdampingan, dan kesimpulan di bagian bawah.

**Narasi:** Halaman ini memperlihatkan perbandingan empat metrik untuk ketiga algoritma. Decision Tree memperoleh performa tertinggi pada hasil evaluasi penelitian ini.

## 8. Kesimpulan dan penutup
**Tampilkan:** kesimpulan website.

**Narasi:** Berdasarkan penelitian terhadap 1.728 data, Decision Tree memperoleh performa terbaik dengan Accuracy 99,13 persen dan F1 Macro 96,84 persen. Model berhasil diimplementasikan dalam aplikasi berbasis website untuk klasifikasi kelayakan mobil. Dataset ini merupakan dataset berbasis model evaluasi dengan fitur kategorikal, bukan hasil pemeriksaan kendaraan nyata. Pengembangan berikutnya dapat menggunakan data kendaraan nyata dan fitur tambahan. Demikian presentasi kelompok kami, terima kasih.

## Checklist sebelum pengumpulan
- [ ] Identitas kelompok dan judul benar.
- [ ] Semua segmen narasi dibagikan.
- [ ] Rekaman Colab menampilkan hasil penelitian yang sebenarnya.
- [ ] Rekaman website menunjukkan ketiga halaman dan hasil prediksi.
- [ ] Tidak ada token, password atau secrets dalam rekaman.
- [ ] Audio jelas, teks terbaca, dan video diekspor ke MP4.
- [ ] Tautan aplikasi dan repository dicantumkan sesuai ketentuan pengumpulan.

**Catatan:** Panduan ini disusun dari hasil proyek yang telah dibahas. Tautan deployment terbaru dan durasi wajib belum dikonfirmasi; gunakan URL aplikasi aktif dan ketentuan dosen. Screenshot asli dapat ditambahkan dari rekaman kelompok.
