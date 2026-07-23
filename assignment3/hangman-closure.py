def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        guesses.append(letter)

        result = ""
        for char in secret_word:
            if char in guesses:
                result += char
            else:
                result += "_"
        print(result)

        return all(char in guesses for char in secret_word)

    return hangman_closure


if __name__ == "__main__":
    secret = input("Enter the secret word: ")

    game = make_hangman(secret)

    won = False
    while not won:
        char = input("Guess a letter: ")
        won = game(char)

    print("You won!")
