
daftar_tugas = []


def tambah_tugas():
    nama = input("Nama tugas: ")
    mata_kuliah = input("Mata kuliah: ")
    deadline = input("Deadline: ")

    tugas = {
        "nama": nama,
        "mata_kuliah": mata_kuliah,
        "deadline": deadline,
        "status": "Belum selesai"
    }

    daftar_tugas.append(tugas)
    print("Tugas berhasil ditambahkan!")


def tampilkan_tugas():
    print("\n=== DAFTAR TUGAS ===")

    if not daftar_tugas:
        print("Belum ada tugas.")
        return

    for nomor, tugas in enumerate(daftar_tugas, start=1):
        print(f"{nomor}. {tugas['nama']}")
        print(f"   Mata kuliah: {tugas['mata_kuliah']}")
        print(f"   Deadline: {tugas['deadline']}")
        print(f"   Status: {tugas['status']}")


def menu():
    while True:
        print("\n=== STUDENT TASK MANAGER ===")
        print("1. Tambah tugas")
        print("2. Tampilkan tugas")
        print("3. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    menu()
