class HangmanEngine:
    MAX_ERRORS = 6
    def __init__(self, word):
        if not isinstance(word, str):
            raise TypeError(f"item '{word}' is not a string!")
        word = word.strip()
        if len(word) == 0:
            raise ValueError(f"Word '{word}' is empty!")
        if not word.isalpha():
            raise ValueError("Only alphabetic word are allowed!")
        
        self.__word = word
        self.__correct_letters = set()
        self.__wrong_letters = set()

    def guess(self, letter):
        if self.is_lost or self.is_won:
            return
        
        if not isinstance(letter, str):
            raise TypeError("Letter must be a string!")

        letter = letter.strip()

        if len(letter) != 1:
            raise ValueError("Exactly one character is required!")

        if not letter.isalpha():
            raise ValueError("Only alphabetic characters are allowed!")
        
        guessed_letters = self.__correct_letters | self.__wrong_letters

        if letter in guessed_letters:
            return

        if letter in self.__word:
            self.__correct_letters.add(letter)
        else:
            self.__wrong_letters.add(letter)

    @property
    def error_count(self):
        return len(self.__wrong_letters)
    
    @property
    def is_lost(self):
        return self.error_count >= self.MAX_ERRORS
    
    @property
    def is_won(self):
        return set(self.__word) == self.__correct_letters
    
    @property
    def masked_word(self):
        mask = ""
        for c in self.__word:
            if c in self.__correct_letters:
                mask += c
            else:
                mask += "_"
        return mask
    
    @property
    def correct_letters(self):
        return self.__correct_letters.copy()
    
    @property
    def wrong_letters(self):
        return self.__wrong_letters.copy()
    
    @property
    def word(self):
        return self.__word