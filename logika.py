# logika.py
# Berisi proses dan perhitungan. Tidak mengurus tampilan atau file.

DAFTAR_STATUS = ["Dibuka", "Proses", "Ditutup"]


def buat_data(nama_perusahaan, posisi, kuota):
    # Mengembalikan satu data lowongan dalam bentuk dictionary.
    return {
        "nama_perusahaan": nama_perusahaan,
        "posisi": posisi,
        "kuota": kuota,
        "status": "Dibuka",
    }


def validasi_jumlah(teks):
    # Mengubah teks menjadi bilangan bulat lebih dari 0.
    # Mengembalikan None kalau bukan angka atau nilainya <= 0.
    try:
        jumlah = int(teks)
    except ValueError:
        return None
    if jumlah <= 0:
        return None
    return jumlah


def validasi_status(teks):
    # Mencocokkan input dengan daftar status, tidak peduli huruf besar/kecil.
    for status in DAFTAR_STATUS:
        if teks.lower() == status.lower():
            return status
    return None


def tambah_data(data, nama_perusahaan, posisi, kuota):
    # Menambahkan satu data baru ke list, lalu mengembalikan list-nya.
    data.append(buat_data(nama_perusahaan, posisi, kuota))
    return data


def cari_data(data, kata_kunci):
    # Mengembalikan list nomor data (mulai dari 1) yang cocok dengan kata kunci.
    hasil = []
    for i in range(len(data)):
        if kata_kunci.lower() in data[i]["nama_perusahaan"].lower():
            hasil.append(i + 1)
        elif kata_kunci.lower() in data[i]["posisi"].lower():
            hasil.append(i + 1)
    return hasil


def ubah_data(data, nomor, field, nilai_baru):
    # Mengubah satu field pada data nomor tertentu.
    # Mengembalikan True kalau berhasil, False kalau nomor tidak ada.
    if nomor < 1 or nomor > len(data):
        return False
    data[nomor - 1][field] = nilai_baru
    return True


def hapus_data(data, nomor):
    # Menghapus data nomor tertentu.
    # Mengembalikan True kalau berhasil, False kalau nomor tidak ada.
    if nomor < 1 or nomor > len(data):
        return False
    data.pop(nomor - 1)
    return True


def hitung_rekap(data):
    # Menghitung jumlah data per status memakai loop dan dictionary.
    rekap = {}
    for status in DAFTAR_STATUS:
        rekap[status] = 0
    for item in data:
        if item["status"] in rekap:
            rekap[item["status"]] = rekap[item["status"]] + 1
        else:
            rekap[item["status"]] = 1
    return rekap
