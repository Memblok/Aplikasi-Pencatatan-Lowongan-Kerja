# Aplikasi Pencatatan Lowongan Kerja

## Identitas

- Nama: Athallah Resya
- Kelas: X RPL
- Nomor absen: 8

## Masalah dan SDG

Informasi lowongan kerja di sekitar sekolah dan kampung sering hanya ditempel di papan pengumuman,
ditulis di grup chat, atau disampaikan dari mulut ke mulut.
Akibatnya banyak lowongan terlewat, dan pencari kerja tidak tahu lowongan mana yang masih dibuka.

Aplikasi ini mencatat lowongan kerja secara digital dengan status **Dibuka**, **Proses**, dan **Ditutup**.
Program ini mendukung **SDG 8 (Pekerjaan Layak dan Pertumbuhan Ekonomi)** karena membantu pencari kerja
menemukan lowongan dengan cepat dan membantu usaha kecil mencatat kebutuhan tenaganya dengan rapi.

## Fitur

1. Tambah lowongan kerja
2. Lihat semua lowongan
3. Ubah lowongan (nama perusahaan, posisi, kuota, status)
4. Hapus lowongan dengan konfirmasi
5. Rekap jumlah lowongan per status
6. Cari lowongan berdasarkan nama perusahaan atau posisi

## Cara Menjalankan

1. Pastikan Python sudah terpasang.
2. Buka terminal di folder `lowongan_kerja`.
3. Jalankan:

```bash
python main.py
```

4. Pilih menu 1 sampai 6, atau 0 untuk keluar.
5. Data otomatis tersimpan di `data.json`.

## Struktur Berkas

| Berkas | Tugas |
|---|---|
| `main.py` | Menu dan tampilan (input dan output ke pengguna) |
| `logika.py` | Proses dan perhitungan (validasi, CRUD, rekap) |
| `db_manager.py` | Baca dan simpan `data.json` |
| `data.json` | Tempat data lowongan kerja |

## Alur Data

```
Pengguna
   |
   v
main.py  ---->  logika.py  ---->  db_manager.py  ---->  data.json
(menu)          (proses)          (baca/simpan)
   ^                                                       |
   |                                                       |
   +------------------ data ditampilkan <------------------+
```

1. `main.py` menerima input dari pengguna.
2. `main.py` memanggil fungsi di `logika.py` untuk memproses data.
3. `db_manager.py` membaca atau menyimpan list data ke `data.json`.
4. `main.py` menampilkan hasilnya ke layar.

## Tabel Uji

| No | Skenario | Input | Hasil yang Diharapkan | Hasil |
|---|---|---|---|---|
| 1 | Tambah lowongan benar | Perusahaan `CV Sinar Jaya`, posisi `Teknisi`, kuota `2` | Data masuk dengan status `Dibuka` | Sesuai |
| 2 | Kuota berisi huruf | Kuota `abc` | Pesan "Input harus angka bulat lebih dari 0", program tidak crash | Sesuai |
| 3 | Kuota nol atau negatif | Kuota `0` lalu `-3` | Input ditolak dan diminta ulang | Sesuai |
| 4 | Ubah nomor data tidak ada | Nomor `99` | Pesan "Nomor tidak ada di daftar" | Sesuai |
| 5 | Hapus data | Pilih nomor, jawab `y` | Data terhapus dan file ikut berubah | Sesuai |
| 6 | File `data.json` hilang | Hapus file lalu jalankan program | Program tetap jalan, data kosong | Sesuai |
| 7 | File `data.json` rusak | Isi file dengan `{rusak` | Pesan file rusak, file lama disimpan jadi `data_rusak.json` | Sesuai |
| 8 | Data tetap ada setelah ditutup | Tambah data, keluar, buka lagi | Data masih tampil | Sesuai |

## Tiga Keputusan Desain

1. **Tiga berkas dipisah sesuai tugas.** `main.py` hanya mengurus tampilan, `logika.py` hanya mengurus proses,
   dan `db_manager.py` hanya mengurus file. Kalau ada bagian yang salah, mudah dicari letaknya.
2. **Semua fungsi memakai `return`.** Contohnya `validasi_jumlah()` mengembalikan angka atau `None`,
   dan `hitung_rekap()` mengembalikan dictionary. Hasilnya bisa dipakai ulang dan mudah diuji.
3. **Status disimpan sebagai teks di dalam dictionary.** Satu data berbentuk
   `{"nama_perusahaan": ..., "posisi": ..., "kuota": ..., "status": ...}`.
   Bentuk ini langsung bisa disimpan ke JSON dan gampang dihitung saat rekap.

## Link Video Presentasi

_(tempel link Google Drive atau YouTube di sini)_

## Catatan Bantuan AI

semua bagian dari project ini dibantu oleh ai. tetapi saya menambahkan beberapa kode agar memperbagus experience yg diberikan dan memperbaiki bug yang ada

_ulis bagian mana yang dibantu AI, misalnya: "Bagian README dan pengecekan error dibantu AI,
kode utama ditulis dan dipahami sendiri.")_
