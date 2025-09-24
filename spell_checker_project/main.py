from spellchecker import SpellChecker

def main():
    print("🔎 Spell Checker using Hash Tables")
    print("Type 'exit' to quit.\n")

    checker = SpellChecker("dictionary.txt")

    while True:
        word = input("Enter a word: ").strip()
        if word.lower() == "exit":
            print("Exiting Spell Checker. Goodbye!")
            break

        correct, suggestions = checker.check_word(word)
        if correct:
            print(f"✅ '{word}' is Correct!\n")
        else:
            print(f"❌ '{word}' is Incorrect.")
            if suggestions:
                print("👉 Did you mean:", ", ".join(suggestions), "\n")
            else:
                print("⚠ No suggestions found.\n")

if __name__ == "__main__":
    main()
