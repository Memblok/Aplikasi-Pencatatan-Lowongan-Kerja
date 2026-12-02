# db_manager.py
# Hanya mengurus baca dan simpan file JSON.

import json
import os

NAMA_FILE = "data.json"


def load_data():
    # Membaca data.json dan mengembalikan list of dictionary.
    # File belum ada: hasilnya list kosong.
    # File rusak: file lama disalin dulu supaya datanya tidak hilang.
    if not os.path.exists(NAMA_FILE):
        return []
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print("File data.json rusak. File lama disimpan sebagai data_rusak.json.")
        os.replace(NAMA_FILE, "data_rusak.json")
        return []
    if type(data) is not list:
        print("Isi data.json bukan list. Data dianggap kosong.")
        return []
    return data


def save_data(data):
    # Menyimpan list data ke data.json.
    with open(NAMA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
