class HashManager:

    def __init__(self):
        self.algorithm = None

    def set_algorithm(self, algorithm):
        self.algorithm = algorithm

    def generate_hash(self, text):

        if self.algorithm is None:
            return "Algoritma hashing belum dipilih!"

        return self.algorithm.generate_hash(text)