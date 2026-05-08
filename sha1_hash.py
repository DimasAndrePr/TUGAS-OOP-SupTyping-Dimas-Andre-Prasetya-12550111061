import hashlib
from hash_algorithm import HashAlgorithm


class SHA1Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha1(text.encode()).hexdigest()