from pwdlib import PasswordHash
from pwdlib.hashers.argon2 import Argon2Hasher

password_hash = PasswordHash((Argon2Hasher(),))


def hash_password(password: str) -> str:
    """Hash a password with Argon2."""
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return password_hash.verify(plain_password, hashed_password)


# print(hash_password("talha123"), "\n")
# print(hash_password("ahsg"), "\n")

# print(hash_password("wewes"), "\n")


# hash = "$argon2id$v=19$m=65536,t=3,p=4$5D5Dd4pgQu1RSZAmQjgaFw$TXeiQ6EfIuH60GrJFEvPls5wxSo7qkYs0cYE2mx+WWc"


# print(verify_password("talha123", hash))
