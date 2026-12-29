
import os
import argparse
import hashlib
import base64
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT_SIZE = 16
ITERATIONS = 600_000


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )
    key = base64.urlsafe_b64encode(
        kdf.derive(password.encode())
    )
    return Fernet(key)


def encrypt_file(source, destination):
    password = getpass("Enter password: ")
    if not password:
        print("Password cannot be empty.")
        return

    with open(source, "rb") as f:
        data = f.read()

    salt = os.urandom(SALT_SIZE)
    cipher = derive_key(password, salt)
    encrypted = cipher.encrypt(data)

    with open(destination, "xb") as f:
        f.write(salt + encrypted)

    print("File encrypted successfully!")


def decrypt_file(source, destination):
    password = getpass("Enter password: ")

    with open(source, "rb") as f:
        content = f.read()

    if len(content) <= SALT_SIZE:
        print("Invalid encrypted file.")
        return

    salt = content[:SALT_SIZE]
    encrypted = content[SALT_SIZE:]

    cipher = derive_key(password, salt)

    try:
        decrypted = cipher.decrypt(encrypted)
    except InvalidToken:
        print("Wrong password! Decryption failed.")
        return

    with open(destination, "xb") as f:
        f.write(decrypted)

    print("File decrypted successfully!")


def hash_file(filename):
    sha = hashlib.sha256()
    with open(filename, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha.update(chunk)
    print(sha.hexdigest())


parser = argparse.ArgumentParser()
sub = parser.add_subparsers(dest="command", required=True)

e = sub.add_parser("encrypt")
e.add_argument("source")
e.add_argument("destination")

d = sub.add_parser("decrypt")
d.add_argument("source")
d.add_argument("destination")

h = sub.add_parser("hash")
h.add_argument("source")

args = parser.parse_args()

try:
    if args.command == "encrypt":
        encrypt_file(args.source, args.destination)
    elif args.command == "decrypt":
        decrypt_file(args.source, args.destination)
    elif args.command == "hash":
        hash_file(args.source)
except FileNotFoundError:
    print("Input file not found.")
except FileExistsError:
    print("Output file already exists. Choose another name.")
except OSError as error:
    print("File error:", error)
