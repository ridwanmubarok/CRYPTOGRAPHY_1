"""
Modul XOR Stream Cipher untuk enkripsi dan dekripsi data
Menggunakan algoritma XOR sederhana dengan kunci yang berulang
"""

def xor_encrypt(plaintext, key):
    """
    Enkripsi plaintext menggunakan XOR cipher

    Args:
        plaintext (str): Teks yang akan dienkripsi
        key (str): Kunci enkripsi

    Returns:
        str: Hasil enkripsi dalam format hexadecimal
    """
    if not plaintext:
        return ""

    # Konversi plaintext dan key ke bytes
    plaintext_bytes = plaintext.encode('utf-8')
    key_bytes = key.encode('utf-8')

    # XOR setiap byte plaintext dengan byte key (berulang)
    encrypted = []
    for i, byte in enumerate(plaintext_bytes):
        key_byte = key_bytes[i % len(key_bytes)]
        encrypted_byte = byte ^ key_byte
        encrypted.append(encrypted_byte)

    # Konversi ke hexadecimal untuk penyimpanan
    return bytes(encrypted).hex()


def xor_decrypt(ciphertext, key):
    """
    Dekripsi ciphertext menggunakan XOR cipher

    Args:
        ciphertext (str): Teks terenkripsi dalam format hexadecimal
        key (str): Kunci dekripsi

    Returns:
        str: Hasil dekripsi (plaintext)
    """
    if not ciphertext:
        return ""

    try:
        # Konversi dari hexadecimal ke bytes
        ciphertext_bytes = bytes.fromhex(ciphertext)
        key_bytes = key.encode('utf-8')

        # XOR setiap byte ciphertext dengan byte key (berulang)
        decrypted = []
        for i, byte in enumerate(ciphertext_bytes):
            key_byte = key_bytes[i % len(key_bytes)]
            decrypted_byte = byte ^ key_byte
            decrypted.append(decrypted_byte)

        # Konversi kembali ke string
        return bytes(decrypted).decode('utf-8')
    except Exception as e:
        print(f"Error saat dekripsi: {e}")
        return ""


# Test fungsi enkripsi/dekripsi
if __name__ == "__main__":
    key = "kunci_rahasia"
    plaintext = "Hello World 123"

    print("=== Test XOR Stream Cipher ===")
    print(f"Plaintext: {plaintext}")

    encrypted = xor_encrypt(plaintext, key)
    print(f"Encrypted (hex): {encrypted}")

    decrypted = xor_decrypt(encrypted, key)
    print(f"Decrypted: {decrypted}")

    print(f"\nBerhasil: {plaintext == decrypted}")
