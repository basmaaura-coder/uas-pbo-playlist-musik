# REST API Playlist Musik (UAS PBO)

## Deskripsi
REST API sederhana untuk mengelola daftar lagu menggunakan Python, Flask,
SQLite, dan konsep Object-Oriented Programming (OOP).

## Fitur CRUD
- Create: menambahkan lagu ke playlist.
- Read: melihat semua lagu atau detail satu lagu.
- Update: mengubah informasi lagu.
- Delete: menghapus lagu dari playlist.

## Penerapan OOP
- `Lagu`: class untuk merepresentasikan objek lagu.
- `Database`: class untuk mengatur koneksi SQLite dan membuat tabel.
- `PlaylistService`: class yang menangani proses CRUD dan validasi data.

## Data lagu
Setiap lagu memiliki:
- judul
- penyanyi
- genre
- tahun

## Persiapan dan cara menjalankan
Pastikan Python sudah terpasang. Buka terminal di folder proyek.

Buat virtual environment (opsional):
```bash
python -m venv venv
```

Aktifkan virtual environment di Windows:
```bash
venv\Scripts\activate
```

Install library:
```bash
pip install -r requirements.txt
```

Jalankan aplikasi:
```bash
python app.py
```

API berjalan di:
`http://127.0.0.1:5000`

Database `playlist.db` dibuat otomatis ketika aplikasi dijalankan.

## Daftar endpoint

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/lagu` | Melihat semua lagu |
| GET | `/lagu/1` | Melihat lagu dengan ID 1 |
| POST | `/lagu` | Menambahkan lagu |
| PUT | `/lagu/1` | Mengubah lagu dengan ID 1 |
| DELETE | `/lagu/1` | Menghapus lagu dengan ID 1 |

## Contoh pengujian dengan Postman atau Thunder Client
Untuk POST dan PUT, pilih Body > raw > JSON.

Contoh JSON:
```json
{
  "judul": "Blinding Lights",
  "penyanyi": "The Weeknd",
  "genre": "Pop",
  "tahun": 2019
}
```

Urutan pengujian:
1. Jalankan aplikasi dengan `python app.py`.
2. Coba `GET /lagu` untuk melihat daftar lagu.
3. Tambahkan lagu menggunakan `POST /lagu`.
4. Lihat detail lagu menggunakan `GET /lagu/1` (sesuaikan ID).
5. Ubah data menggunakan `PUT /lagu/1`.
6. Hapus lagu menggunakan `DELETE /lagu/1`.

## Identitas
NIM: [STI202504256]
Nama: [Basma Aura Ekriest Rahayu]
Link GitHub: [https://github.com/basmaaura-coder/uas-pbo-playlist-musik]
