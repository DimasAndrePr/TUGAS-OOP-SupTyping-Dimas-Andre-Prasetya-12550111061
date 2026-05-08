import hashlib
from hash_algorithm import HashAlgorithm


class SHA256Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha256(text.encode()).hexdigest()