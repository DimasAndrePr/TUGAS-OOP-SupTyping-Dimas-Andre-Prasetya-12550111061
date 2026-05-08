import hashlib
from hash_algorithm import HashAlgorithm


class SHA512Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha512(text.encode()).hexdigest()