from enum import Enum
from pathlib import Path
import json
from random import choice
from language_config import Language, LanguageConfig


class Difficulty(Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class WordBank:
    def __init__(self, language=Language.PERSIAN):
        self.__language_config = LanguageConfig(language)
        file_path = Path(__file__).resolve().parent / "words" / f"{self.__language_config.language.value}.json"
        if not file_path.is_file():
            raise FileNotFoundError(f"language '{language}' not found!")

        with open(file_path, "r", encoding="utf-8") as file:
            self.__words = json.load(file)
        if not isinstance(self.__words, dict):
            raise TypeError(f"'{self.__words}' is not a dict!")
        
        seen_words = set()
        for d in Difficulty:
            if d.value not in self.__words:
                raise KeyError(f"Key '{d.value}' not found!")
            if not isinstance(self.__words[d.value], list):
                raise TypeError(f"value '{d.value}' is not a List!")
            if not self.__words[d.value]:
                raise ValueError(f"Word list '{d.value}' is empty!")
            
            for word in self.__words[d.value]:
                if not isinstance(word, str):
                    raise TypeError(f"item '{word}' is not a string!")
                if not word.strip():
                    raise ValueError(f"Empty word found in '{d.value}'!")
                if not (3 <= len(word) <= 12):
                    raise ValueError(f"Word '{word}' in '{d.value}' must be between 3 and 12 characters!")
                
                normalized_word = self.__language_config.normalize(word)
                if not set(normalized_word).issubset(self.__language_config.allowed_letters):
                    raise ValueError(f"Word '{word}' contains invalid letters in '{d.value}'!")
                
                if normalized_word in seen_words:
                    raise ValueError(f"Duplicate word '{word}' found in '{d.value}'!")
                seen_words.add(normalized_word)


    def get_word(self, difficulty=Difficulty.EASY):
        if not isinstance(difficulty, Difficulty):
            raise TypeError("difficulty is not allowed")
        
        words = self.__words[difficulty.value]
        return choice(words)

# if __name__ == "__main__":
#     try:
#         bank = WordBank("fa")
#         for f in Difficulty:
#             print(bank.get_word(f))
#     except(FileNotFoundError, TypeError, KeyError, ValueError) as e:
#         print(e)

# try:
#     bank = WordBank("fa")
#     print(bank.get_word(Difficulty.HARD))
# except ValueError as e:
#     print(e)


# bank = WordBank("fa")
# print(bank.get_word(Difficulty.EASY))