import os
import base64
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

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

def buat_kunci(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def halaman_enkripsi():
    clear_screen()
    print("========== ENKRIPSI PESAN ==========")
    pesan = input("\nMasukkan pesan:\n")
    password = getpass("\nMasukkan password:\n")

    if not pesan or not password:
        print("\nPesan dan password tidak boleh kosong!")
        input("\nTekan ENTER untuk kembali...")
        menu_utama()
        return

    salt = os.urandom(16)
    token = Fernet(buat_kunci(password, salt)).encrypt(pesan.encode())
    ciphertext = base64.urlsafe_b64encode(salt + token).decode()

    print("\nProses enkripsi berhasil!")
    print("\nCiphertext:")
    print(ciphertext)
    print("\n====================================")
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


