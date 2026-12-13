import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def halaman_dekripsi():
    clear_screen()
    print("           DEKRIPSI PESAN")
    print("----------------------------------")
    ciphertext = input("\nMasukkan Ciphertext: ")
    password = input("Masukkan Password: ")
    print("\nCiphertext dan password berhasil diterima.")
    input("\nTekan ENTER untuk kembali...")
    menu_utama()

def menu_utama(): 
    clear_screen()
    print("         SELAMAT DATANG!")
    print("   Program Enkripsi dan Dekripsi")
    print("------------------------------------")
    print()
    print("Menu Utama")
    print("1. Enkripsi Pesan")
    print("2. Dekripsi Pesan")
    print("3. Keluar")
    pilihan = input ("Pilih Menu: ")

    if pilihan == "1":
        halaman_enkripsi()

    elif pilihan == "2":
        halaman_dekripsi()

    elif pilihan == "3":
        print("Terima kasih telah menggunakan program!")

    else:
        print("Pilihan tidak valid!")
        input("Tekan Enter untuk kembali")
        menu_utama()

menu_utama()


