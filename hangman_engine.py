from random import choice

class HangmanEngine:
    MAX_ERRORS = 6
    MAX_HELPS = 5
    def __init__(self, word):
        if not isinstance(word, str):
            raise TypeError(f"item '{word}' is not a string!")
        word = word.strip()
        if len(word) == 0:
            raise ValueError(f"Word '{word}' is empty!")
        if not word.isalpha():
            raise ValueError("Only alphabetic word are allowed!")
        
        self.__word = word
        self.__normalized_word = self.__normalize(self.__word)
        self.__correct_letters = set()
        self.__wrong_letters = set()
        self.__eliminated_letters = set()

    def __normalize(self, text):
        text = text.replace("آ", "ا")
        text = text.replace("ي", "ی")
        text = text.replace("ك", "ک")
        return text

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

        letter = self.__normalize(letter)
        
        guessed_letters = self.__correct_letters | self.__wrong_letters | self.__eliminated_letters

        if letter in guessed_letters:
            return

        if letter in self.__normalized_word:
            self.__correct_letters.add(letter)
        else:
            self.__wrong_letters.add(letter)

    def help(self, alphabet):
        if not self.can_help:
            return None
        
        excluded_letters = set(self.__normalized_word) | self.__wrong_letters | self.__eliminated_letters

        candidates = set()
        for a in alphabet:
            if self.__normalize(a) not in excluded_letters:
                candidates.add(a)

        if not candidates:
            return None
        
        letter = choice(list(candidates))
        self.__eliminated_letters.add(self.__normalize(letter))
        return letter

    @property
    def error_count(self):
        return len(self.__wrong_letters)
    
    @property
    def is_lost(self):
        return self.error_count >= self.MAX_ERRORS
    
    @property
    def is_won(self):
        return set(self.__normalized_word) == self.__correct_letters
    
    @property
    def remaining_helps(self):
        return self.MAX_HELPS - len(self.__eliminated_letters)
    
    @property
    def can_help(self):
        return not self.is_lost and not self.is_won and self.remaining_helps > 0

    @property
    def masked_word(self):
        mask = ""
        for c in self.__word:
            if self.__normalize(c) in self.__correct_letters:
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