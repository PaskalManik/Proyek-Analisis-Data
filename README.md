# E-Commerce Data Analysis Project (Brazilian E-Commerce)

## 📊 Project Overview

Proyek ini bertujuan untuk menganalisis data e-commerce dari dataset publik Olist (Brazilian E-Commerce). Analisis difokuskan pada perilaku pembelian pelanggan (repeat order) dan performa kategori produk sepanjang tahun 2017-2018. Hasil analisis disajikan dalam bentuk Jupyter Notebook dan dashboard interaktif menggunakan Streamlit.

## 📋 Daftar Pertanyaan Bisnis

1. **Berapa persentase pelanggan yang melakukan pembelian berulang (repeat order) dibandingkan pelanggan yang hanya membeli satu kali selama periode 2017–2018, dan dari state mana pelanggan repeat order terbanyak berasal?**
2. **10 kategori produk apa yang menyumbang pendapatan terbesar dan 10 kategori apa yang paling sedikit terjual selama tahun 2018, serta berapa rata-rata harga per transaksinya?**

## 📁 Project Structure

```
submission/
├── dashboard/
│   └── dashboard.py                  # Dashboard interaktif Streamlit
├── data/                             # Dataset CSV (Olist)
├── notebook.ipynb                    # Analisis data lengkap (Notebook)
├── requirements.txt                  # Python dependencies
├── README.md                         # Dokumentasi proyek
└── url.txt                           # Link dashboard (jika dideploy)
```

## 🚀 Cara Menjalankan

### 1. Install Dependencies
Pastikan Anda memiliki Python terinstal, lalu jalankan:
```bash
pip install -r requirements.txt
```

### 2. Jalankan Dashboard Streamlit
Navigasi ke folder proyek dan jalankan:
```bash
streamlit run dashboard/dashboard.py
```
Dashboard akan otomatis terbuka di browser Anda (biasanya pada port 8501).

## 📊 Dashboard Features

Dashboard "Insights Pro" memiliki beberapa fitur utama:
- **Executive Overview**: Ringkasan KPI seperti Total Orders, Revenue, Avg Review Score, dan Tren Penjualan bulanan.
- **Product Performance**: Visualisasi kategori produk top berdasarkan pendapatan dan volume penjualan.
- **Geographic Analysis**: Peta kepadatan pelanggan dan kontribusi pendapatan berdasarkan negara bagian (state).
- **Logistics & Satisfaction**: Analisis hubungan antara waktu pengiriman dengan skor ulasan pelanggan.

## 📈 Key Findings (Berdasarkan Notebook)

### 1. Perilaku Pelanggan (Repeat Order)
- Sekitar **97% pelanggan** hanya melakukan satu kali pembelian (one-time buyer).
- Hanya sekitar **3% pelanggan** yang melakukan pembelian berulang (repeat buyer).
- Negara bagian **SP (São Paulo)** merupakan asal repeat buyer terbanyak, diikuti oleh RJ (Rio de Janeiro) dan MG (Minas Gerais).

### 2. Performa Produk (2018)
- Kategori dengan pendapatan terbesar didominasi oleh **Health & Beauty**, **Watches & Gifts**, dan **Bed Bath Table**.
- Rata-rata harga per transaksi bervariasi secara signifikan antar kategori, memberikan gambaran mengenai daya beli pelanggan di berbagai segmen.

## 💡 Rekomendasi Bisnis

1. **Customer Retention**: Karena tingkat repeat order sangat rendah (~3%), perusahaan perlu menginisiasi program loyalitas atau promosi khusus untuk mendorong pembelian kembali.
2. **Geographic Focus**: Optimasi logistik dan pemasaran di wilayah São Paulo sangat krusial karena merupakan basis pelanggan terbesar.
3. **Product Optimization**: Fokus pada kategori high-revenue seperti Health & Beauty untuk kampanye iklan, sembari mengevaluasi kategori yang kurang laku untuk efisiensi stok.

## 📚 Technologies Used

- **Data Processing**: Python, Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Dashboard**: Streamlit
- **Environment**: Jupyter Notebook

## 📝 Author
- **Name**: Paskal Irvaldi Manik
- **Email**: cdcc319d6y0623@student.devacademy.id
- **ID**: CDCC319D6Y0623

## 📅 Project Period
Data Range: September 2016 - October 2018
