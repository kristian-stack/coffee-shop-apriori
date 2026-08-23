# ☕ Analisis Pola Pembelian Konsumen Coffee Shop Menggunakan Algoritma Apriori untuk Rekomendasi Bundling Menu

![Python](https://img.shields.io/badge/Python-3.9+-7B241C?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Mlxtend](https://img.shields.io/badge/Mlxtend-Apriori-C9A24B?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-Interactive-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

Aplikasi web interaktif **Market Basket Analysis (MBA)** berbasis **Streamlit** dan **Algoritma Apriori** yang dirancang khusus untuk menganalisis pola transaksi konsumen *coffee shop* dan menghasilkan rekomendasi otomatis strategi **Paket Bundling Menu** & *cross-selling*.

---

## 📌 Fitur Utama

- **🏠 Beranda / Overview**: Summary metrik utama (Total Transaksi, Produk Unik, Frequent Itemsets, Rules), deskripsi bisnis, glosarium metrik (*Support*, *Confidence*, *Lift*), dan diagram alur analisis.
- **📂 Upload & Eksplorasi Data**: Upload file Excel `.xlsx` dengan format `product_detail` dipisahkan tanda pipe `|`. Dilengkapi data sample bawaan 500 transaksi dan tombol *download template Excel*.
- **📊 Analisis Frekuensi Produk**: Grafik batang interaktif Plotly menampilkan Top-N produk terlaris.
- **🧩 Frequent Itemsets (Apriori)**: Identifikasi kombinasi itemset produk berdasarkan ambang batas `min_support` interaktif dengan filter panjang itemset (`length`).
- **💡 Association Rules & Rekomendasi Bundling**:
  - Filter `min_confidence` & minimum `Lift` ratio.
  - Pencarian kata kunci & filter produk tertentu.
  - **Kartu Rekomendasi Bundling Visual (Fitur Andalan)** lengkap dengan badge nilai Lift, Confidence, Support, dan narasi insight otomatis bahasa natural.
  - Scatter Plot interaktif Plotly (Support vs Confidence).
  - Ekspor hasil rules ke file CSV.
- **📈 Kesimpulan & Insight Bisnis**: Ringkasan otomatis rekomendasi berbasis data dan 4 pilar strategi implementasi bisnis (Menu Bundling, Display Layout, Training Kasir, Promo Dinamis).

---

## 🎨 Tema & Desain Visual

Aplikasi ini menggunakan palet warna khas coffee shop yang hangat dan elegan:
- **Maroon Utama:** `#7B241C` & `#6B1E23`
- **Maroon Gelap:** `#4A1518`
- **Cream Background:** `#FAF3E7` & `#FFF8F0`
- **Gold Accent:** `#C9A24B`

---

## 📁 Struktur Direktori

```text
DEPLOY DAMING II/
├── app.py                # Main Streamlit Dashboard Application
├── data_processing.py    # Preprocessing, TransactionEncoder, Apriori & Association Rules
├── charts.py             # Visualisasi Plotly Interaktif
├── styles.py             # Custom CSS Palette Maroon & Cream
├── sample_data.py        # Generator Data Transaksi Sample Coffee Shop
├── requirements.txt      # Dependensi Library Python
├── .gitignore            # File Pengecualian Git
└── README.md             # Dokumentasi Proyek
```

---

## 📄 Format Data Transaksi (Excel)

File dataset harus dalam format Excel (`.xlsx`) dengan kolom wajib bernama **`product_detail`**. Setiap baris berisi daftar item produk yang dibeli dalam satu transaksi, dipisahkan oleh tanda pipe (`|`).

**Contoh isi file Excel:**

| product_detail |
| :--- |
| `Caffe Latte \| Croissant \| Chocolate Muffin` |
| `Espresso \| Chocolate Muffin` |
| `Caramel Macchiato \| Cinnamon Roll` |
| `Caffe Latte \| Croissant` |

---

## 💻 Cara Menjalankan Secara Lokal

1. **Clone Repositori ini:**
   ```bash
   git clone https://github.com/USERNAME_ANDA/NAMA_REPOSITORI.
   cd NAMA_REPOSITORI
   ```

2. **Install Dependensi Library:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```

4. Buka browser di alamat: `http://localhost:8501`

---

## 📱 Cara Membuka Aplikasi di HP (2 Metode)

### Metode 1: Deploy GRATIS ke Streamlit Community Cloud (Rekomendasi Utama 🌍)
Agar aplikasi dapat dibuka oleh siapa saja dan di perangkat apa saja (HP Android/iPhone, Tablet, Laptop) secara publik 24/7:

1. Upload seluruh file proyek ini ke repositori publik di **GitHub**.
2. Buka dan login ke **[share.streamlit.io](https://share.streamlit.io)** menggunakan akun GitHub Anda.
3. Klik tombol **"New app"**.
4. Pilih repositori GitHub Anda, set branch ke `main`, dan set *Main file path* ke `app.py`.
5. Klik **"Deploy!"**.
6. Dalam 1-2 menit, Anda akan mendapatkan URL publik (contoh: `https://coffee-shop-apriori.streamlit.app`) yang **bisa dibuka dari HP di mana saja!**

---

### Metode 2: Akses Wi-Fi Lokal (Tanpa Deploy Online 🏠)
Jika laptop dan HP Anda terhubung ke **jaringan Wi-Fi yang sama**:

1. Jalankan `streamlit run app.py` di laptop Anda.
2. Perhatikan output **Network URL** pada terminal, contoh: `http://192.168.100.124:8501`.
3. Buka browser di HP Anda (Chrome/Safari) dan ketikkan alamat Network URL tersebut (contoh: `http://192.168.100.124:8501`).
4. Dashboard otomatis terbuka dan dapat diakses dengan responsif di layar HP!

---

## 🛠️ Teknologi yang Digunakan

- **Language:** Python 3.9+
- **Framework:** Streamlit
- **Data Mining / MBA:** Mlxtend (`TransactionEncoder`, `apriori`, `association_rules`)
- **Data Manipulation:** Pandas, NumPy
- **Visualization:** Plotly Express & Graph Objects
- **Excel Handling:** OpenPyXL, XlsxWriter
