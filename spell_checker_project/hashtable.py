class HashTable:
    def __init__(self, size=10007):  # prime number for less collision
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, word):
        return sum(ord(c) for c in word) % self.size

    def insert(self, word):
        h = self._hash(word)
        if word not in self.table[h]:
            self.table[h].append(word)

    def search(self, word):
        h = self._hash(word)
        return word in self.table[h]
