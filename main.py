
import struct
import getpass
from PIL import Image
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Konfigurasi PixGuard
ITERATIONS = 600_000
SALT_LENGTH = 16
KEY_LENGTH = 16
NONCE_LENGTH = 12
TAG_LENGTH = 16
MAGIC = b"PXGD"


# 1. Membentuk kunci AES menggunakan PBKDF2
def derive_key(passphrase, salt):
    return PBKDF2(
        passphrase.encode("utf-8"),
        salt,
        dkLen=KEY_LENGTH,
        count=ITERATIONS,
        hmac_hash_module=SHA256
    )


# 2. Enkripsi pesan menggunakan AES-128-GCM
def encrypt_message(message, passphrase):
    salt = get_random_bytes(SALT_LENGTH)
    nonce = get_random_bytes(NONCE_LENGTH)

    key = derive_key(passphrase, salt)

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    ciphertext, tag = cipher.encrypt_and_digest(
        message.encode("utf-8")
    )

    # Format payload:
    # Salt + Nonce + Tag + Ciphertext
    payload = salt + nonce + tag + ciphertext

    return payload


# 3. Menyisipkan payload ke dalam citra PNG
def embed_lsb(image_path, payload, output_path):
    image = Image.open(image_path).convert("RGB")

    width, height = image.size
    pixels = list(image.getdata())

    # Header: Magic (4 byte) + panjang payload (4 byte)
    header = MAGIC + struct.pack(">I", len(payload))
    data = header + payload

    # Mengubah byte menjadi bit (MSB first)
    bits = [
        (byte >> shift) & 1
        for byte in data
        for shift in range(7, -1, -1)
    ]

    capacity = (width * height * 3) // 8

    if len(data) > capacity:
        raise ValueError("Kapasitas gambar tidak mencukupi!")

    # Penyisipan bit pada kanal RGB
    for i, bit in enumerate(bits):
        pixel_index = i // 3
        channel_index = i % 3

        pixel = list(pixels[pixel_index])

        pixel[channel_index] = (
            (pixel[channel_index] & 254) | bit
        )

        pixels[pixel_index] = tuple(pixel)

    image.putdata(pixels)
    image.save(output_path, format="PNG")

    print("Pesan berhasil disisipkan!")
    print("File:", output_path)


# 4. Mengekstrak payload dari citra PNG
def extract_lsb(image_path):
    image = Image.open(image_path).convert("RGB")

    width, height = image.size
    pixels = list(image.getdata())

    def read_bytes(start_bit, byte_count):
        result = bytearray()

        for i in range(byte_count):
            value = 0

            for j in range(8):
                bit_index = start_bit + (i * 8) + j
                pixel_index = bit_index // 3
                channel_index = bit_index % 3

                bit = (
                    pixels[pixel_index][channel_index] & 1
                )

                value = (value << 1) | bit

            result.append(value)

        return bytes(result)

    # Membaca header 8 byte
    header = read_bytes(0, 8)

    if header[:4] != MAGIC:
        raise ValueError("Data PixGuard tidak ditemukan!")

    payload_length = struct.unpack(
        ">I", header[4:8]
    )[0]

    capacity = (width * height * 3) // 8 - 8

    if payload_length < 44 or payload_length > capacity:
        raise ValueError("Payload tidak valid!")

    # Membaca payload setelah header
    payload = read_bytes(64, payload_length)

    return payload


# 5. Dekripsi pesan menggunakan AES-128-GCM
def decrypt_message(payload, passphrase):
    minimum_length = SALT_LENGTH + NONCE_LENGTH + TAG_LENGTH

    if len(payload) < minimum_length:
        raise ValueError("Payload terlalu pendek!")

    # Memisahkan komponen payload
    salt = payload[:16]
    nonce = payload[16:28]
    tag = payload[28:44]
    ciphertext = payload[44:]

    key = derive_key(passphrase, salt)

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    # Memverifikasi tag sebelum mengembalikan pesan
    plaintext = cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    return plaintext.decode("utf-8")


# 6. Menu utama program
def main():
    print("=== PIXGUARD ===")
    print("1. Enkripsi dan sisipkan pesan")
    print("2. Ekstraksi dan dekripsi pesan")

    choice = input("Pilih menu: ")

    try:
        if choice == "1":
            image_path = input("Masukkan lokasi gambar: ")
            message = input("Masukkan pesan rahasia: ")
            passphrase = getpass.getpass("Passphrase: ")

            payload = encrypt_message(message, passphrase)

            embed_lsb(
                image_path,
                payload,
                "pixguard_output.png"
            )

        elif choice == "2":
            image_path = input("Masukkan lokasi PNG: ")
            passphrase = getpass.getpass("Passphrase: ")

            payload = extract_lsb(image_path)

            message = decrypt_message(
                payload,
                passphrase
            )

            print("\nPesan berhasil didekripsi:")
            print(message)

        else:
            print("Pilihan tidak tersedia!")

    except Exception as error:
        print("Proses gagal:", error)


if __name__ == "__main__":
    main()
