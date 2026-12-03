# main.py
# Menu dan tampilan aplikasi pencatatan lowongan kerja.

import logika
import db_manager


def tampilkan_menu():
    print("\n=== PENCATATAN LOWONGAN KERJA ===")
    print("1. Tambah lowongan")
    print("2. Lihat semua lowongan")
    print("3. Ubah lowongan")
    print("4. Hapus lowongan")
    print("5. Rekap status")
    print("6. Cari lowongan")
    print("0. Keluar")


def tampilkan_data(data):
    # Menampilkan semua data dengan nomor urut.
    if len(data) == 0:
        print("Belum ada data lowongan.")
        input("tekan enter untuk kembali...")
        return
    print(f"{'No':<4}{'Perusahaan':<20}{'Posisi':<18}{'Kuota':<8}Status")
    for i in range(len(data)):
        item = data[i]
        print(f"{i + 1:<4}{item['nama_perusahaan']:<20}{item['posisi']:<18}{item['kuota']:<8}{item['status']}")
    input("tekan enter untuk kembali...")


def input_teks(label):
    # Meminta input teks dan mengulang kalau kosong.
    while True:
        teks = input(label).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong.")
        input("tekan enter untuk kembali...")


def input_angka(label):
    # Meminta input angka bulat lebih dari 0.
    while True:
        teks = input(label)
        jumlah = logika.validasi_jumlah(teks)
        if jumlah is not None:
            return jumlah
        print("Input harus angka bulat lebih dari 0.")
        input("tekan enter untuk kembali...")


def pilih_nomor(data, label):
    # Meminta nomor data yang benar-benar ada di daftar.
    while True:
        teks = input(label)
        nomor = logika.validasi_jumlah(teks)
        if nomor is None:
            print("Input harus angka bulat lebih dari 0.")
            input("tekan enter untuk kembali...")
        elif nomor > len(data):
            print("Nomor tidak ada di daftar.")
            input("tekan enter untuk kembali...")
        else:
            return nomor


def menu_tambah(data):
    nama_perusahaan = input_teks("Nama perusahaan : ")
    posisi = input_teks("Posisi          : ")
    kuota = input_angka("Kuota           : ")
    logika.tambah_data(data, nama_perusahaan, posisi, kuota)
    if db_manager.save_data(data):
        print("Lowongan berhasil ditambahkan.")
    input("tekan enter untuk kembali...")


def menu_ubah(data):
    if len(data) == 0:
        print("Belum ada data lowongan.")
        input("tekan enter untuk kembali...")
        return
    tampilkan_data(data)
    nomor = pilih_nomor(data, "Nomor data yang diubah : ")

    print("1. Nama perusahaan")
    print("2. Posisi")
    print("3. Kuota")
    print("4. Status")
    while True:
        pilihan = input("Pilih field (1-4) : ").strip()
        if pilihan in ["1", "2", "3", "4"]:
            break
        print("Pilihan harus 1 sampai 4.")
        input("tekan enter untuk kembali...")

    if pilihan == "1":
        nilai = input_teks("Nama perusahaan baru : ")
        logika.ubah_data(data, nomor, "nama_perusahaan", nilai)
    elif pilihan == "2":
        nilai = input_teks("Posisi baru : ")
        logika.ubah_data(data, nomor, "posisi", nilai)
    elif pilihan == "3":
        nilai = input_angka("Kuota baru : ")
        logika.ubah_data(data, nomor, "kuota", nilai)
    else:
        while True:
            teks = input("Status baru (Dibuka/Proses/Ditutup) : ")
            nilai = logika.validasi_status(teks)
            if nilai is not None:
                break
            print("Status harus Dibuka, Proses, atau Ditutup.")
        logika.ubah_data(data, nomor, "status", nilai)

    if db_manager.save_data(data):
        print("Lowongan berhasil diubah.")
    input("tekan enter untuk kembali...")


def menu_hapus(data):
    if len(data) == 0:
        print("Belum ada data lowongan.")
        return
    tampilkan_data(data)
    nomor = pilih_nomor(data, "Nomor data yang dihapus : ")
    konfirmasi = input("Yakin hapus? (y/n) : ").strip()
    if konfirmasi.lower() != "y":
        print("Hapus dibatalkan.")
        return
    logika.hapus_data(data, nomor)
    if db_manager.save_data(data):
        print("Lowongan berhasil dihapus.")
    input("tekan enter untuk kembali...")
    


def menu_rekap(data):
    # Menampilkan jumlah lowongan per status.
    rekap = logika.hitung_rekap(data)
    print("=== REKAP STATUS LOWONGAN ===")
    for status in logika.DAFTAR_STATUS:
        print(f"{status:<10}: {rekap[status]}")
    print(f"{'Total':<10}: {len(data)}")
    input("tekan enter untuk kembali...")


def menu_cari(data):
    kata_kunci = input_teks("Kata kunci : ")
    hasil = logika.cari_data(data, kata_kunci)
    if len(hasil) == 0:
        print("Lowongan tidak ditemukan.")
        input("tekan enter untuk kembali...")
        return
    for nomor in hasil:
        item = data[nomor - 1]
        print(f"{nomor}. {item['nama_perusahaan']} - {item['posisi']} - kuota {item['kuota']} - {item['status']}")
    input("tekan enter untuk kembali...")


def main():
    data = db_manager.load_data()
    while True:
        tampilkan_menu()
        try:
            pilihan = input("Pilih menu : ").strip()
            if pilihan == "1":
                menu_tambah(data)
            elif pilihan == "2":
                tampilkan_data(data)
            elif pilihan == "3":
                menu_ubah(data)
            elif pilihan == "4":
                menu_hapus(data)
            elif pilihan == "5":
                menu_rekap(data)
            elif pilihan == "6":
                menu_cari(data)
            elif pilihan == "0":
                print("Terima kasih.")
                break
            else:
                print("Menu tidak ada. Pilih 0 sampai 6.")
                input("tekan enter untuk kembali...")
        except (KeyboardInterrupt, EOFError):
            print("\nProgram dihentikan.")
            break
        except Exception as e:
            print("Terjadi kesalahan:", e)
            print("Data terakhir tetap aman di file.")
            input("tekan enter untuk kembali...")
            


if __name__ == "__main__":
    main()
