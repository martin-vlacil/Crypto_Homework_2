from hashlib import shake_256
import math

LAMBDA = 32
SALT = shake_256(b"666").digest(LAMBDA)

def MerkleTree(message: bytes, salt: bytes) -> bytes:
    # 1.
    message_length = len(message)
    if message_length <= LAMBDA:
        return message
    # 2. 
    l = math.ceil(math.log2(message_length / LAMBDA))
    # 3.
    zero_bytestring = zeros((2 ** l) * LAMBDA - message_length)
    message_prime = message + zero_bytestring
    # 4. 
    hash_bytestring = b""
    for i in range(0, 2 ** (l - 1)):
        message_part = message_prime[2 * i * LAMBDA:2 * i * LAMBDA + 2 * LAMBDA]
        h = shake_256(salt + message_part).digest(LAMBDA)
        hash_bytestring = hash_bytestring + h
    # 5.
    return MerkleTree(hash_bytestring, salt)


def zeros(message_length: int) -> bytes:
    return bytes(message_length)

def main():
    hash_short_message()
    hash_two_different_messages()

def hash_short_message():
    message = b"A"*10

    hash = MerkleTree(message, SALT)
    print(f"Message before hashing: {message}")
    print(f"Message after hashing: {hash}")
    print("Messages are the same since it is too short, algorithm terminates immediatly.")
    
def hash_two_different_messages():
    m1 = b"A"*50
    m2 = b"B"*150

    h1 = MerkleTree(m1, SALT)
    h2 = MerkleTree(m2, SALT)

    print(f"Hash 1: {h1}")
    print(f"Hash 2: {h2}")
    print("Different messages have different hashes as expected and algorithm terminates.")

    print(f"Length of message 1 before hashing: {len(m1)}, length of message 2 before hashing: {len(m2)}")
    print("Both starting messages are different lengths initially.")
    print(f"Length of hash 1: {len(h1)}, length of hash 2: {len(h2)}.")
    print("No matter the starting length, the algorithm maps the length to 32 as expected")

if __name__ == "__main__":
    main()