USER = "bisa"
PW = "000"

data_jadwal = {
    "1": ["UPACARA BENDERA", "PJOK", "BAHASA INDONESIA", "PAI"],
    "2": ["REKAYASA TEKNOLOGI", "P5 2", "PPKN", "K3LH"],
    "3": ["IPAS", "P5 1", "MENEGEMEN PROYEK", "BIMBINGAN KONSELING"],
    "4": ["SEJARAH", "PEMOGRAMAN BERORIENTASI OBJEK", "SENI MUSIK", "PEMOGRAMAN DASAR"],
    "5": ["INFORMATIKA", "MATEMATIKA", "BAHASA INGGRIS"]
}

print('===============================================')
print("##       UJIAN PRAKTIK SEMESTER GANJIL       ##")
print("##           PROGRAM JADWAL PELAJARAN        ##")
print("##           LIEFLAM RUSWANDI X TEL 8        ##")
print('===============================================')

def login():
    percobaan = 0
    max_percobaan = 3

    while percobaan < max_percobaan:
        user = input("Masukan Username: ")
        pw = input("Masukan Password: ")

        if user == USER and pw == PW:
            print("Login Berhasil.")
            return True
        else:
            percobaan += 1
            print(f"Username atau Password dalah. Tersisa {max_percobaan - percobaan} percobaan.")

    return False

if login():
    while True:
        print("\nPilihlah hari untuk melihat jadwal-nya (ketik 'keluar' untuk keluar).")
        print("1. SENIN")
        print("2. SELASA")
        print("3. RABU")
        print("4. KAMIS")
        print("5. JUMAT")

        pilihan = input("Pilih 1/2/3/4/5 atau keluar: ")

        if pilihan in data_jadwal:
            jadwal = data_jadwal[pilihan]

            if pilihan == "1":
                hari = "Senin"
            elif pilihan == "2":
                hari = "Selasa"
            elif pilihan == "3":
                hari = "Rabu"
            elif pilihan == "4":
                hari = "Kamis"
            elif pilihan == "5":
                hari = "Jumat"

            print(f"\nBerikut jadwal di hari {hari}.")
            for hari in jadwal:
                print(f" - {hari}")

        elif pilihan == "keluar":
            print("Terima kasih telah menggunakan program ini.")
            break

        else:
            print("\nPilihan tidak sesuai. Coba lagi.")

else:
    print("Akses ditolak. Program ditutup.")

