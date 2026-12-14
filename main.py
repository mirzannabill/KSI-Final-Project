import os
import base64
import binascii
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import InvalidToken

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def halaman_dekripsi():
    clear_screen()
    print("========== DEKRIPSI PESAN ==========")

    ciphertext = input("\nMasukkan Ciphertext:\n")
    password = getpass("\nMasukkan Password:\n")

    if not ciphertext or not password:
        print("\nCiphertext dan password tidak boleh kosong!")
        input("\nTekan ENTER untuk kembali...")
        return

    try:
        data = base64.b64decode(
            ciphertext.encode("ascii"),
            altchars=b"-_",
            validate=True
        )

        salt = data[:16]
        token = data[16:]

        if len(salt) != 16 or not token:
            raise ValueError("Format ciphertext tidak valid.")

        kunci = buat_kunci(password, salt)

        pesan_asli = Fernet(kunci).decrypt(token)

        plaintext = pesan_asli.decode("utf-8")

        print("========== DEKRIPSI BERHASIL! ==========")
        print("\nPesan Asli:")
        print(plaintext)

    except InvalidToken:
        print("\nDekripsi gagal!")
        print("Password salah atau ciphertext telah diubah.")

    except (ValueError, binascii.Error, UnicodeEncodeError):
        print("\nFormat ciphertext tidak valid!")

    input("\nTekan ENTER untuk kembali...")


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


