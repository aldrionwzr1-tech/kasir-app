# 🛒 Kasir App (Point of Sale API)

Aplikasi kasir berbasis REST API menggunakan Python (Flask) dan SQLite.
Project ini dibuat untuk mengelola produk, transaksi penjualan, dan laporan kasir secara sederhana.

---

## 🚀 Fitur Utama

* CRUD Produk (Create, Read, Update, Delete)
* Transaksi Penjualan
* Perhitungan otomatis total harga
* Pengurangan stok otomatis
* Riwayat transaksi
* Detail transaksi (JOIN tabel)

---

## 🛠️ Tech Stack

* Python
* Flask
* SQLite
* Thunder Client / Postman (API Testing)

---

## 📂 Struktur Project

```
kasir-app/
│
├── app.py
├── kasir.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Cara Menjalankan Project

### 1. Clone Repository

```
git clone https://github.com/username/kasir-app.git
cd kasir-app
```

### 2. Buat Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependency

```
pip install flask
```

### 4. Jalankan Aplikasi

```
python app.py
```

Aplikasi akan berjalan di:

```
http://127.0.0.1:5000
```

---

## 🔌 API Endpoints

### 📦 Produk

| Method | Endpoint       | Deskripsi          |
| ------ | -------------- | ------------------ |
| POST   | /products      | Tambah produk      |
| GET    | /products      | Ambil semua produk |
| PUT    | /products/{id} | Update produk      |
| DELETE | /products/{id} | Hapus produk       |

---

### 💳 Transaksi

| Method | Endpoint           | Deskripsi         |
| ------ | ------------------ | ----------------- |
| POST   | /transactions      | Buat transaksi    |
| GET    | /transactions      | Riwayat transaksi |
| GET    | /transactions/{id} | Detail transaksi  |

---

## 🧪 Contoh Request

### Tambah Produk

```json
{
  "nama_produk": "Indomie",
  "harga": 3000,
  "stok": 10
}
```

---

### Transaksi

```json
{
  "items": [
    {
      "product_id": 1,
      "jumlah": 2
    }
  ]
}
```

---

## 📸 Screenshot

Tambahkan screenshot dari:

* Thunder Client (API request)
* hasil response JSON

---

## 🎯 Tujuan Project

Project ini dibuat untuk:

* Melatih backend development dengan Python
* Memahami REST API
* Mengelola database relasional
* Persiapan portfolio untuk dunia kerja

---

## 🚀 Pengembangan Selanjutnya

* Sistem login (admin & kasir)
* Export laporan (Excel / PDF)
* Frontend (React / HTML)
* Deploy ke server

---

## 👨‍💻 Author

Nama: Aldrion Wijaya
Role: Backend Developer (Python)

---
