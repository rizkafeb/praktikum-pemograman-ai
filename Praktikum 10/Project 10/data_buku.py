import os

FILE_NAME = "data_buku.txt"


def pastikan_file_ada():
    """Membuat file data_buku.txt jika belum ada."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            pass


def show_menu():
    """Menampilkan daftar menu utama."""
    print("\n" + "=" * 35)
    print("   PROGRAM DATA JUDUL BUKU")
    print("=" * 35)
    print("[1] Tambah Data Buku")
    print("[2] Tampilkan Data Buku")
    print("[3] Cari Data Buku")
    print("[4] Edit / Update Data Buku")
    print("[5] Hapus Data Buku") 
    print("[6] Hapus Semua Data Buku")
    print("[7] Keluar")
    print("=" * 35)


def insert_data():
    """Menu 1: Menambahkan judul buku ke dalam file."""
    while True:
        judul = input("\nMasukkan judul buku: ").strip()
        if not judul:
            print("Judul buku tidak boleh kosong!")
        else:
            with open(FILE_NAME, "a", encoding="utf-8") as f:
                f.writelines([judul + "\n"])
            print(f"Buku '{judul}' berhasil ditambahkan!")

        lagi = input("Mau isi lagi? (y/t): ").strip().lower()
        if lagi != "y":
            input("Tekan Enter untuk kembali ke menu...")
            break


def show_data():
    """Menu 2: Menampilkan seluruh judul buku secara terurut (abjad)."""
    pastikan_file_ada()
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        isi = [baris.strip() for baris in f.readlines() if baris.strip()]

    print("\n--- DAFTAR JUDUL BUKU ---")
    if len(isi) == 0:
        print("Belum ada data buku yang masuk.")
    else:
        isi.sort(key=str.lower)
        for i, judul in enumerate(isi, start=1):
            print(f"{i}. {judul}")
    input("\nTekan Enter untuk kembali ke menu...")


def search_data():
    """Menu 3: Mencari judul buku di dalam file."""
    pastikan_file_ada()
    cari = input("\nMasukkan judul buku yang ingin dicari: ").strip()

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        isi = [baris.strip() for baris in f.readlines() if baris.strip()]

    ditemukan = False
    for judul in isi:
        if judul.lower() == cari.lower():
            ditemukan = True
            break

    if ditemukan:
        print(f"Buku '{cari}' ditemukan!")
    else:
        print(f"Buku '{cari}' tidak ditemukan.")
    input("Tekan Enter untuk kembali ke menu...")


def edit_data():
    """Menu 4: Mengubah judul buku yang sudah ada."""
    pastikan_file_ada()
    target = input("\nMasukkan judul buku yang ingin di-update: ").strip()

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        isi = [baris.strip() for baris in f.readlines() if baris.strip()]

    ditemukan = False
    for i in range(len(isi)):
        if isi[i].lower() == target.lower():
            judul_baru = input("Masukkan judul buku yang baru: ").strip()
            if judul_baru:
                judul_lama = isi[i]
                isi[i] = judul_baru
                ditemukan = True
                print(
                    f"Buku '{judul_lama}' berhasil di-update menjadi '{judul_baru}'!"
                )
            else:
                print("Judul baru tidak boleh kosong. Update dibatalkan.")
                ditemukan = True
            break

    if ditemukan:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for judul in isi:
                f.write(judul + "\n")
    else:
        print(f"Buku '{target}' tidak ditemukan.")
    input("Tekan Enter untuk kembali ke menu...")


def delete_data():
    """Menu 5: Menghapus satu judul buku tertentu."""
    pastikan_file_ada()
    target = input("\nMasukkan judul buku yang ingin dihapus: ").strip()

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        isi = [baris.strip() for baris in f.readlines() if baris.strip()]

    isi_baru = [judul for judul in isi if judul.lower() != target.lower()]

    if len(isi_baru) == len(isi):
        print(f"Buku '{target}' tidak ditemukan.")
    else:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for judul in isi_baru:
                f.write(judul + "\n")
        print(f"Buku '{target}' telah dihapus.")
    input("Tekan Enter untuk kembali ke menu...")


def delete_all():
    """Menu 6: Menghapus seluruh data buku dengan konfirmasi."""
    konfirmasi = (
        input("\nApakah kamu yakin akan menghapus semua data buku? (y/t): ")
        .strip()
        .lower()
    )
    if konfirmasi == "y":
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            pass
        print("Semua data buku berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")
    input("Tekan Enter untuk kembali ke menu...")


def selected_menu():
    """Menjalankan menu sesuai pilihan user."""
    pastikan_file_ada()
    while True:
        show_menu()
        pilihan = input("Pilih menu [1-7]: ").strip()

        if pilihan == "1":
            insert_data()
        elif pilihan == "2":
            show_data()
        elif pilihan == "3":
            search_data()
        elif pilihan == "4":
            edit_data()
        elif pilihan == "5":
            delete_data()
        elif pilihan == "6":
            delete_all()
        elif pilihan == "7":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Masukkan pilihan sesuai nomor menu (1-7)!")


if __name__ == "__main__":
    selected_menu()