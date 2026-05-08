import hashlib
from hash_algorithm import HashAlgorithm


class MD5Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.md5(text.encode()).hexdigest()