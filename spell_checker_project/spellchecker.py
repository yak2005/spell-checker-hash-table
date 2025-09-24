from hashtable import HashTable

class SpellChecker:
    def __init__(self, dictionary_file):
        self.dictionary = HashTable()
        self.load_dictionary(dictionary_file)

    def load_dictionary(self, filename):
        try:
            with open(filename, "r") as f:
                for line in f:
                    self.dictionary.insert(line.strip().lower())
        except FileNotFoundError:
            print("Dictionary file not found!")
            exit()

    def generate_candidates(self, word):
        letters = 'abcdefghijklmnopqrstuvwxyz'
        splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]

        deletes = [L + R[1:] for L, R in splits if R]
        inserts = [L + c + R for L, R in splits for c in letters]
        replaces = [L + c + R[1:] for L, R in splits if R for c in letters]
        transposes = [L + R[1] + R[0] + R[2:] for L, R in splits if len(R) > 1]

        return set(deletes + inserts + replaces + transposes)

    def check_word(self, word):
        word = word.lower()
        if self.dictionary.search(word):
            return True, []
        else:
            suggestions = [w for w in self.generate_candidates(word) if self.dictionary.search(w)]
            return False, suggestions[:10]
