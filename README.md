# Dashboard Penjualan (Sales Dashboard)

Sebuah aplikasi dashboard berbasis PySide6 untuk memvisualisasikan dan mengelola data penjualan.

## Fitur-Fitur

- **Visualisasi Data**: Menampilkan data penjualan di dalam `QTableWidget`.
- **Grafik (Chart)**: Menampilkan Grafik Batang (Bar Chart) dan Diagram Lingkaran (Pie Chart) menggunakan Matplotlib untuk memvisualisasikan distribusi penjualan berdasarkan kategori.
- **Penyaringan (Filter)**: Memungkinkan penyaringan data berdasarkan kategori.
- **Ekspor Grafik**: Mengekspor grafik yang dihasilkan ke dalam format file PNG.
- **Operasi CRUD**: Menambahkan, Mengubah, dan Menghapus data penjualan. Perubahan akan langsung terlihat di dalam database, tabel, dan grafik.
- **UI Responsif**: Antarmuka pengguna (UI) akan menyesuaikan dengan rapi saat ukuran jendela (window) diubah.

## Sumber Data

Aplikasi ini menggunakan database SQLite lokal (`sales.db`). Pada saat dijalankan untuk pertama kalinya, aplikasi akan menginisialisasi database tersebut dengan 50 data sampel dari file `sales_data.csv`.

### Struktur Tabel (`sales`)
- `id` (INTEGER PRIMARY KEY): Pengidentifikasi unik (ID).
- `date` (TEXT): Tanggal transaksi (dengan format YYYY-MM-DD).
- `category` (TEXT): Kategori produk (contoh: Elektronik, Pakaian).
- `product` (TEXT): Nama produk.
- `quantity` (INTEGER): Jumlah barang yang terjual.
- `price` (REAL): Harga satuan barang.
- `total` (REAL): Total harga (jumlah barang * harga satuan).

## Persiapan & Cara Menjalankan

1. Pastikan Anda telah menginstal *library* yang dibutuhkan:
   ```bash
   pip install PySide6 pandas matplotlib
   ```

2. Jalankan aplikasinya:
   ```bash
   cd app
   python main_window.py
   ```