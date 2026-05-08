from abc import ABC, abstractmethod


class HashAlgorithm(ABC):

    @abstractmethod
    def generate_hash(self, text):
        pass