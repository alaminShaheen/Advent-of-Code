import hashlib

def take_input():
    secret_key = ""
    with open("input.txt", "r") as f:
        secret_key = f.read()
    return secret_key

def solve(secret_key):
    number = 282749
    target = "0" * 6
    while True:
        payload = f"{secret_key}{number}".encode("utf-8")
        md5_hex = hashlib.md5(payload).hexdigest()

        if md5_hex.startswith(target):
            print(md5_hex)
            break
        number += 1
    return number

print(solve(take_input()))