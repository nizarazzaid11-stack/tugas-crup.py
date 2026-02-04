from prettytable import PrettyTable

data = []

def tambah_data():
    print("===== TAMBAH DATA =====")
    id = int(input("Masukkan ID      : "))
    nama = input("Masukkan Nama    : ")
    kelas = input("Masukkan Kelas   : ")

    data.append({
        "id": id,
        "nama": nama,
        "kelas": kelas
    })

    print("✅ Data berhasil ditambahkan")

def tampil_data():
    print("\n===== DATA SISWA =====")

    if len(data) == 0:
        print("Data masih kosong")
        return

    table = PrettyTable()
    table.field_names = ["ID", "Nama", "Kelas"]

    for d in data:
        table.add_row([d["id"], d["nama"], d["kelas"]])

    print(table)
    print()

def ubah_data():
    print("===== UBAH DATA =====")
    id_cari = int(input("Masukkan ID yang ingin diubah: "))

    for d in data:
        if d["id"] == id_cari:
            d["nama"] = input("Nama baru  : ")
            d["kelas"] = input("Kelas baru : ")
            print("✅ Data berhasil diubah")
            return

def hapus_data():
    tampil_data()
    if len(data) > 0:
        index = int(input("Masukkan index data yang mau dihapus: "))
        if index >= 0 and index < len(data):
            data.pop(index)
            print("✅ Data berhasil dihapus!")
        else:
            print("❌ Index tidak valid.")  

    print("❌ Data tidak ditemukan")


while True:
    print("===== MENU =====")
    print("1. Tambah data")
    print("2. Tampilkan data")
    print("3. Ubah data")
    print("4. Hapus data")
    print("0. Keluar")

    pilihan = int(input("Pilih menu: "))

    if pilihan == 1:
        tambah_data()
    elif pilihan == 2:
        tampil_data()
    elif pilihan == 3:
        ubah_data()
    elif pilihan == 4:
        hapus_data()
    elif pilihan == "0":
        print("Program selesai. Terima kasih.")
        break
    else:
        print("❌ Menu tidak tersedia\n")




