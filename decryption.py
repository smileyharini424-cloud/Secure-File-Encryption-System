
import os
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def decrypt_file(file_path, password, output_path):
    try:
        with open(file_path, "rb") as file:
            content = file.read()

        if len(content) < 48 or content[:4] != b"ENC1":
            raise ValueError("Invalid encrypted file!")

        salt = content[4:20]
        nonce = content[20:32]
        encrypted_data = content[32:]

        key = hashlib.scrypt(
            password.encode(),
            salt=salt,
            n=2**14,
            r=8,
            p=1,
            dklen=32
        )

        aes = AESGCM(key)

        decrypted_data = aes.decrypt(
            nonce,
            encrypted_data,
            None
        )

        if os.path.exists(output_path):
            raise FileExistsError("Output file already exists!")

        with open(output_path, "wb") as file:
            file.write(decrypted_data)

        return output_path

    except FileExistsError:
        raise
    except Exception as error:
        raise ValueError(
            f"Decryption failed! Check your password or file. Details: {error}"
        )
