# Proyek Analisis Data E-Commerce 🛍️

Proyek ini merupakan analisis data dari Brazilian E-Commerce Public Dataset. Dashboard ini dibuat untuk memvisualisasikan performa penjualan dan perilaku pelanggan.

**Streamlit App:** [E-Commerce Insights Pro](https://eyoefs4yzggtykexnxvjur.streamlit.app/)

## 1. Setup Environment - Anaconda
```bash
conda create --name main-ds python=3.9
conda activate main-ds
pip install -r requirements.txt
```

## 2. Setup Environment - Terminal atau Command Prompt
```bash
mkdir proyek_analisis_data
cd proyek_analisis_data
python -m venv venv
venv\Scripts\activate  # Untuk Windows
# source venv/bin/activate  # Untuk Mac/Linux
pip install -r requirements.txt
```

## 3. Jalankan Dashboard Streamlit
Pastikan file `main_data.csv` sudah tersedia di dalam folder `dashboard` (dihasilkan dari notebook), lalu jalankan:
```bash
streamlit run dashboard/dashboard.py
```
